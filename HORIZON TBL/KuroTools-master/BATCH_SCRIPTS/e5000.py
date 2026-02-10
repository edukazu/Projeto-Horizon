from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "e5000",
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
	name= "CHR_SHOW",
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
	name= "EVENT_FINALIZE",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_08",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_08_END",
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
	name= "MayaEvent04_14_08_1",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MayaEvent04_14_08_2",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MayaEvent04_14_08_2ChrDisp",
	input_args  = [UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MayaEvent04_14_08_3",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MayaEvent04_14_08_4",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MayaEvent04_14_08_4ChrDisp",
	input_args  = [UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0), INT(0), INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MayaEvent04_14_08_4ChrDissapear",
	input_args  = [UNDEF(0x9)],
	output_args = [FLOAT(1.0)],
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
	name= "SelectScene",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(1)],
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
	name= "chr_attach_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "chr_change_skin",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(0)],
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
	name= "chr_create_joint_controller",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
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
	name= "chr_is_exist",
	input_args  = [UNDEF(0x1)],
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
	name= "chr_look_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "chr_release_animeclip_by_anifunc",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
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
	name= "chr_reset_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_reset_light_rot",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "chr_set_joint_rot",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_joint_scl",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_light_rot",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(-1)],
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
	name= "chr_set_rot",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_shadow_dir",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "chr_update",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "chr_wait_animeclip_frame_from_end",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "effect_attach_maya_scene_node",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), INT(3), INT(0)],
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
	name= "effect_set_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "effect_stop",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), FLOAT(0.0)],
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
	name= "event_maya_scene_detach_camera",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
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
	name= "event_maya_scene_set_camera",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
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
	name= "game_change_high_speed_mode_disable",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_return_to_title",
	input_args  = [],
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
	name= "global_work",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_change_env",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "mes_coordinate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_message_close",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_set_chr_text_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "movie_wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "pad_vibrate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_create",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(-1), INT(-1), INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_hide",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_release",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_show",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "printCount",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "savedata_open_menu",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_blur_set_default",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_blur_set_radial",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0)],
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
	name= "screen_dof_set_focus_camera_look",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_focus_chr",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = ['', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(3)],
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
	name= "screen_line_blur_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0)],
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
	name= "sound_get_voice_language",
	input_args  = [],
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
	name= "sound_play_se",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_voice",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)],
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
	name= "sound_set_voice_volume",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "sound_wait_voice",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "terminate",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "trophy_unlock",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_close_cinema_frame",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_close_cutin",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_create_cutin",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_cutin_add_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_open_cutin",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_set_cutin_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_set_cutin_back_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_set_cutin_vertex",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "wait_timer",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x2bd10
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
#original file addr: 0x2bd22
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
#original file addr: 0x2bd38
    set_current_function("terminate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions terminate

    Command("Cmd_system_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2bd53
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
#original file addr: 0x2bd69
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
#original file addr: 0x2bd7f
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
#original file addr: 0x2bda9
    set_current_function("chr_set_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_rot

    Command("Cmd_characters_01", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2bdce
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
#original file addr: 0x2bde9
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
#original file addr: 0x2be04
    set_current_function("chr_look_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_chr

    Command("Cmd_characters_05", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2be24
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
#original file addr: 0x2be4e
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
#original file addr: 0x2be69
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
#original file addr: 0x2be9d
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
#original file addr: 0x2bec2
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
#original file addr: 0x2beec
    set_current_function("chr_wait_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(25), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_animeclip

    Command("Cmd_characters_19", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2bf07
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
#original file addr: 0x2bf27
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
#original file addr: 0x2bf56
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
#original file addr: 0x2bf85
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
#original file addr: 0x2bfaa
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
#original file addr: 0x2bfcf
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
#original file addr: 0x2bfef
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
#original file addr: 0x2c005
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
#original file addr: 0x2c020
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
#original file addr: 0x2c036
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
#original file addr: 0x2c065
    set_current_function("event_maya_scene_set_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_set_camera

    Command("Cmd_event_13", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c080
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
#original file addr: 0x2c0a0
    set_current_function("event_maya_scene_detach_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_detach_camera

    Command("Cmd_event_0A", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c0bb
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
#original file addr: 0x2c0db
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
#original file addr: 0x2c0f6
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
#original file addr: 0x2c11b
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
#original file addr: 0x2c140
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
#original file addr: 0x2c156
    set_current_function("mes_message_close")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_message_close

    Command("Cmd_text_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c171
    set_current_function("sound_set_voice_volume")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_set_voice_volume

    Command("Cmd_sound_0E", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c191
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
#original file addr: 0x2c1ca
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
#original file addr: 0x2c1e5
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
#original file addr: 0x2c205
    set_current_function("pad_vibrate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(7), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions pad_vibrate

    Command("Cmd_unknown_2_00", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c22f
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
#original file addr: 0x2c24f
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
#original file addr: 0x2c265
    set_current_function("trophy_unlock")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(9), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions trophy_unlock

    Command("Cmd_unknown_3_00", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c27b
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
#original file addr: 0x2c28d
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
#original file addr: 0x2c2a3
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
#original file addr: 0x2c2b0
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
#original file addr: 0x2c2bd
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
#original file addr: 0x2c2ca
    set_current_function("wait_timer")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions wait_timer

    Command("Cmd_system_1E", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c2e0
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
#original file addr: 0x2c2e9
    set_current_function("map_change_env")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_change_env

    Command("Cmd_map_0A", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c2ff
    set_current_function("map_set_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_color

    Command("Cmd_map_0E", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c32e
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
#original file addr: 0x2c349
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
#original file addr: 0x2c36e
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
#original file addr: 0x2c384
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
#original file addr: 0x2c3a5
    set_current_function("chr_release_animeclip_by_anifunc")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(38), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions chr_release_animeclip_by_anifunc

    Command("Cmd_characters_26", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c3c6
    set_current_function("chr_wait_animeclip_frame_from_end")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(212), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_animeclip_frame_from_end

    Command("Cmd_characters_D4", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c3e6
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
#original file addr: 0x2c416
    set_current_function("chr_attach_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(89), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_set_alpha

    Command("Cmd_characters_59", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c43c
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
#original file addr: 0x2c457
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
#original file addr: 0x2c481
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
#original file addr: 0x2c4a1
    set_current_function("chr_set_light_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(99), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_light_rot

    Command("Cmd_characters_63", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c4cb
    set_current_function("chr_reset_light_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(100), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_reset_light_rot

    Command("Cmd_characters_64", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c4e1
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
#original file addr: 0x2c4fc
    set_current_function("chr_update")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(128), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_update

    Command("Cmd_characters_80", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c512
    set_current_function("chr_create_joint_controller")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(129), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_create_joint_controller

    Command("Cmd_characters_81", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c52d
    set_current_function("chr_set_joint_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(132), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_joint_rot

    Command("Cmd_characters_84", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c566
    set_current_function("chr_set_joint_scl")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(133), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_joint_scl

    Command("Cmd_characters_85", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c59f
    set_current_function("chr_is_exist")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_is_exist

    Command("Cmd_characters_97", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c5b1
    set_current_function("chr_change_skin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(158), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_change_skin

    Command("Cmd_characters_9E", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c5d1
    set_current_function("chr_set_shadow_dir")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(182), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_shadow_dir

    Command("Cmd_characters_B6", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c5f1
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
#original file addr: 0x2c610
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
#original file addr: 0x2c628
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
#original file addr: 0x2c635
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
#original file addr: 0x2c642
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
#original file addr: 0x2c662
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
#original file addr: 0x2c66f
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
#original file addr: 0x2c694
    set_current_function("mes_set_chr_text_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_set_chr_text_color

    Command("Cmd_text_11", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c6af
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
#original file addr: 0x2c6d4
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
#original file addr: 0x2c6f4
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
#original file addr: 0x2c71e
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
#original file addr: 0x2c734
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
#original file addr: 0x2c746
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
#original file addr: 0x2c758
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
#original file addr: 0x2c773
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
#original file addr: 0x2c785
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
#original file addr: 0x2c7aa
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
#original file addr: 0x2c7ca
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
#original file addr: 0x2c7f9
    set_current_function("effect_stop")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_stop

    Command("Cmd_unknown_5_03", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c81e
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
#original file addr: 0x2c866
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
#original file addr: 0x2c8bd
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
#original file addr: 0x2c914
    set_current_function("effect_attach_maya_scene_node")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_attach_maya_scene_node

    Command("Cmd_unknown_5_09", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c96b
    set_current_function("effect_set_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_color

    Command("Cmd_unknown_5_13", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c99f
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
#original file addr: 0x2c9c9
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
#original file addr: 0x2c9fd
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
#original file addr: 0x2ca27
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
#original file addr: 0x2ca56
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
#original file addr: 0x2ca71
    set_current_function("sound_play_voice")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(32), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_voice

    Command("Cmd_sound_20", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2caa5
    set_current_function("sound_wait_voice")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(37), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_wait_voice

    Command("Cmd_sound_25", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cac0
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
#original file addr: 0x2cb00
    set_current_function("sound_get_voice_language")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(45), UNDEF(0x0)],
    )

#Instructions sound_get_voice_language

    Command("Cmd_unknown_06_2D", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cb09
    set_current_function("savedata_open_menu")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(17), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions savedata_open_menu

    Command("Cmd_unknown_7_03", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cb1f
    set_current_function("portrait_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_create

    Command("Cmd_portraits_00", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cb53
    set_current_function("portrait_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_release

    Command("Cmd_portraits_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cb69
    set_current_function("portrait_show")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_show

    Command("Cmd_portraits_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cb7f
    set_current_function("portrait_hide")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_hide

    Command("Cmd_portraits_03", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cb95
    set_current_function("portrait_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_alpha

    Command("Cmd_portraits_05", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cbba
    set_current_function("screen_blur_set_default")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_blur_set_default

    Command("Cmd_unknown_8_00", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cbd5
    set_current_function("screen_blur_set_radial")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_blur_set_radial

    Command("Cmd_unknown_8_02", [LoadVar("PARAM_14"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_15", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cc31
    set_current_function("screen_line_blur_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(32), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_line_blur_attach_chr

    Command("Cmd_Auto_Fix_19_32", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cc88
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
#original file addr: 0x2cc9e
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
#original file addr: 0x2ccbe
    set_current_function("screen_dof_set_focus_camera_look")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_camera_look

    Command("Cmd_unknown_8_07", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ccd9
    set_current_function("screen_dof_set_focus_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_chr

    Command("Cmd_unknown_8_08", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cd12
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
#original file addr: 0x2cd37
    set_current_function("ui_close_cinema_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

#Instructions ui_close_cinema_frame

    Command("Cmd_ui_08", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cd44
    set_current_function("ui_create_cutin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_create_cutin

    Command("Cmd_ui_0D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cd64
    set_current_function("ui_set_cutin_vertex")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_set_cutin_vertex

    Command("Cmd_ui_0E", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cd93
    set_current_function("ui_cutin_add_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_cutin_add_chr

    Command("Cmd_ui_0F", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cdae
    set_current_function("ui_open_cutin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_open_cutin

    Command("Cmd_ui_11", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cdc9
    set_current_function("ui_close_cutin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_close_cutin

    Command("Cmd_ui_12", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cde4
    set_current_function("ui_set_cutin_back_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(25), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_set_cutin_back_color

    Command("Cmd_ui_19", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ce0e
    set_current_function("ui_set_cutin_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_set_cutin_alpha

    Command("Cmd_ui_25", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ce33
    set_current_function("game_return_to_title")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions game_return_to_title

    Command("Cmd_achievements_02", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ce40
    set_current_function("game_change_high_speed_mode_disable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

#Instructions game_change_high_speed_mode_disable

    Command("Cmd_achievements_20", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ce49
    set_current_function("CHR_SHOW")
    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions CHR_SHOW

    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_0"), INT(2)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ce88
    set_current_function("CHR_ERASE")
    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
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
#original file addr: 0x2cec7
    set_current_function("Init")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), 'ef_obj_b026', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(0), UNDEF(0x0), INT(800), UNDEF(0x0), FLOAT(-660.328857421875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), 'world', UNDEF(0x0), INT(30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), 'world', UNDEF(0x0), INT(500), UNDEF(0x0), INT(500), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("chr_create", [INT(40611), 'ef_obj_b026', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_pos", [INT(40611), INT(0), INT(800), FLOAT(-660.328857421875), FLOAT(0.0)])
    CallFunction("chr_create_joint_controller", [INT(40611), 'world'])
    CallFunction("chr_set_joint_rot", [INT(40611), 'world', INT(30), INT(0), INT(0), INT(0), FLOAT(0.19999998807907104), INT(3)])
    CallFunction("chr_set_joint_scl", [INT(40611), 'world', INT(500), INT(500), INT(500), INT(0), FLOAT(0.19999998807907104), INT(3)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cfcb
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
#original file addr: 0x2cfe3
    set_current_function("EV_04_14_08")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(1075), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.599998474121094), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.27400016784668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'chr5001_c49', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr5502', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(1020), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(370000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_08

    CallFunction("EVENT_BEGIN", [INT(1075)])
    CallFunction("camera_lookat", [FLOAT(0.0), FLOAT(1.1999998092651367), FLOAT(-12.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.599998474121094), FLOAT(0.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.27400016784668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(40321), 'chr5001_c49', '', INT(0)])
    CallFunction("chr_create", [INT(116), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr5502', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40321), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(116), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("MayaEvent04_14_08_1", [INT(0), INT(1)])
    CallFunction("MayaEvent04_14_08_2", [INT(0), INT(1)])
    CallFunction("MayaEvent04_14_08_3", [INT(0), INT(1)])
    CallFunction("MayaEvent04_14_08_4", [INT(0), INT(1)])
    CallFunction("CHR_ERASE", [INT(0)])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("CHR_ERASE", [INT(3)])
    CallFunction("CHR_ERASE", [INT(40301)])
    CallFunction("CHR_ERASE", [INT(40601)])
    CallFunction("CHR_ERASE", [INT(40602)])
    CallFunction("mes_set_chr_text_color", [INT(40321), INT(8)])
    CallFunction("chr_set_pos", [INT(40321), FLOAT(0.0), FLOAT(0.0), FLOAT(-12.0), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(1.0), FLOAT(0.0), FLOAT(-12.0), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-1.0), FLOAT(0.0), FLOAT(-12.0), FLOAT(180.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("game_change_high_speed_mode_disable", [])
    CallFunction("SOUND_PLAY_BGM", [INT(1020), INT(5), INT(0), FLOAT(0.0), INT(370000), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("MayaEvent04_14_08_1", [INT(0), INT(0)])
    CallFunction("CHR_ERASE", [INT(40321)])
    CallFunction("CHR_ERASE", [INT(116)])
    CallFunction("CHR_ERASE", [INT(40601)])
    CallFunction("CHR_SHOW", [INT(0)])
    CallFunction("CHR_SHOW", [INT(3)])
    CallFunction("CHR_SHOW", [INT(2)])
    CallFunction("CHR_SHOW", [INT(40301)])
    CallFunction("CHR_SHOW", [INT(40602)])
    CallFunction("MayaEvent04_14_08_2", [INT(0), INT(0)])
    CallFunction("CHR_SHOW", [INT(40321)])
    CallFunction("CHR_ERASE", [INT(0)])
    CallFunction("CHR_ERASE", [INT(3)])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("CHR_ERASE", [INT(40301)])
    CallFunction("CHR_ERASE", [INT(40602)])
    CallFunction("MayaEvent04_14_08_3", [INT(0), INT(0)])
    CallFunction("CHR_SHOW", [INT(0)])
    CallFunction("CHR_SHOW", [INT(3)])
    CallFunction("CHR_SHOW", [INT(2)])
    CallFunction("MayaEvent04_14_08_4", [INT(0), INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2d68e
    set_current_function("EV_04_14_08_END")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EyecatchSoundStop', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['ed93_ed', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(9204), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(9104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(52), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(303), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(42), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(301), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SelectTitleNo', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetArchiveMovieOpen', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Save Clear Data', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return to Title Screen', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_08_END

    CallFunction("event_reset_allskip", [])
    CallFunctionFromAnotherScript("sound", "EyecatchSoundStop", [])
    CallFunction("fade_out", [FLOAT(0.5), INT(1), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("fade_in", [FLOAT(1.0), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("movie_play", ['ed93_ed', INT(0), INT(1)])
    CallFunction("sound_get_voice_language", [])
    JumpWhenFalse("Loc_0", equal(LoadResult(0), INT(1)))
    CallFunction("sound_play_bgm", [INT(9204), INT(0), INT(0), INT(0), INT(0), INT(0)])
    JUMP('Loc_1')

    Label("Loc_0")

    CallFunction("sound_play_bgm", [INT(9104), INT(0), INT(0), INT(0), INT(0), INT(0)])

    Label("Loc_1")

    CallFunction("movie_wait", [INT(0)])
    CallFunction("sound_stop_bgm", [INT(0), INT(0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("trophy_unlock", [INT(52)])
    CallFunction("global_work", [INT(11)])
    AssignVar("VAR_0", equal(LoadResult(0), INT(4)))
    CallFunction("flag", [INT(303)])
    JumpWhenFalse("Loc_2", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("trophy_unlock", [INT(42)])

    Label("Loc_2")

    CallFunction("set_flag", [INT(301)])
    CallFunctionFromAnotherScript("system", "SelectTitleNo", [])
    CallFunctionFromAnotherScript("system", "SetArchiveMovieOpen", [])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(2)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(2.0)])

    Label("Loc_7")

    JumpWhenFalse("Loc_3", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Salvar Dados Completos', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Voltar à Tela Título', INT(1)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(0), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_4", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_5", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_6", equal(LoadResult(0), INT(1)))
    JUMP('Loc_4')

    Label("Loc_5")

    CallFunction("savedata_open_menu", [INT(2)])
    JUMP('Loc_4')

    Label("Loc_6")

    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(2)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("game_return_to_title", [])
    JUMP('Loc_4')

    Label("Loc_4")

    POP(4)
    JUMP('Loc_7')

    Label("Loc_3")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2dacc
    set_current_function("MayaEvent04_14_08_1")
    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(9067), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'chr5001_c49', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'chr5001_c49', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_01', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_02', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_03', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_06', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_4b', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'AniEv_04_14_08_1_01b', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'AniEv_04_14_08_1_01c', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'g06etc01g', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'ef_obj_b026', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'equ0301', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chrx010', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), 'event/ev3my04_14_08_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), 'event/ev3my04_14_08_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), 'event/ev3my04_14_08_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), 'event/ev3my04_14_08_03', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), 'event/ev3my04_14_08_04', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), 'event/ev3my04_14_08_05', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), 'event/ev3my04_14_08_06', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), 'event/ev3my04_14_08_07', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), 'event/ev3my04_14_08_08', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3050), UNDEF(0x0), 'event/ev3my04_14_08_09', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), 'battle/scrl07', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), 'battle/scrl10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), 'battle/scrl09', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3074), UNDEF(0x0), 'battle/scrl02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3076), UNDEF(0x0), 'event/ev3my04_14_08_30', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evmd40_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_00', UNDEF(0x0), 'ev_04_14_08_1_00', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_00b', UNDEF(0x0), 'ev_04_14_08_1_00b', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_01', UNDEF(0x0), 'ev_04_14_08_1_01', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_01b', UNDEF(0x0), 'ev_04_14_08_1_01b', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_01c', UNDEF(0x0), 'ev_04_14_08_1_01c', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_02', UNDEF(0x0), 'ev_04_14_08_1_02', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_03', UNDEF(0x0), 'ev_04_14_08_1_03', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_04', UNDEF(0x0), 'ev_04_14_08_1_04', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_05', UNDEF(0x0), 'ev_04_14_08_1_05', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_06', UNDEF(0x0), 'ev_04_14_08_1_06', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_4b', UNDEF(0x0), 'ev_04_14_08_1_4b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vis3_5000', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'vis3_5001', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'vis3_5002', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'vis3_5003', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'vis3_5004', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'vis3_5005', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'vis3_5006', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), 'vis3_5007', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), 'vis3_5008', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(1020), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(370000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), 'vis3_5101', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), 'vis3_5102', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0), 'vis3_5104', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0), 'vis3_5105', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_5107', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), 'vis3_5108', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), 'vis3_5109', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), 'vis3_5110', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), 'vis3_5112', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'chr5001_c49', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(265), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_00', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), 'Game_Point', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), INT(571), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(130), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(210), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.500175476074219), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_00b', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41620), UNDEF(0x0), FLOAT(-16.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(55), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(110), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.533660888671875), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_1_01', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), 'Game_Point', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), INT(546), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Center_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3076), UNDEF(0x0), INT(575), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(575), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Head', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(575), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41044), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41366), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(70), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(575), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), INT(570), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(-0.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3050), UNDEF(0x0), INT(549), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(549), UNDEF(0x0), INT(116), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(6), UNDEF(0x0), INT(-13), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0), 'Right_eye', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3050), UNDEF(0x0), INT(16), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), INT(116), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(13), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0), 'Left_eye', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(549), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(6.090000152587891), UNDEF(0x0), FLOAT(1.11899995803833), UNDEF(0x0), FLOAT(5.340000152587891), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_01b', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(116), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_1_01b', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.567001342773438), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(80), UNDEF(0x0), INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_01c', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(116), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_1_01c', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41158), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(549), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(549), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(116), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), 'So pretty...', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40354), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(24.56696319580078), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(549), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(265), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_02', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_1_02', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Center_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3074), UNDEF(0x0), INT(573), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41620), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), '???', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40362), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(55), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.900245666503906), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Center_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_03', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_1_03', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(39), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(45), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40363), UNDEF(0x0), '<C4>Five, four, three...', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.28349304199219), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_04', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40430), UNDEF(0x0), '<C4>Two, one...', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(800), UNDEF(0x0), INT(1100), UNDEF(0x0), INT(144), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40364), UNDEF(0x0), '<C4>Zero. Grand Reset, rebuild.', UNDEF(0x0), INT(10), UNDEF(0x0), '<C8>Zero. Grand Reset, activate.', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(3), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1920), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1080), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1920), UNDEF(0x0), INT(1080), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'Game_Point', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_1_4b', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_4b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41120), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41147), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(230), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40365), UNDEF(0x0), '<C4>Regressing space-time to aftermath of Great', UNDEF(0x0), INT(10), UNDEF(0x0), 'Collapse: Septian Calendar Year 0.', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(330), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(405), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), 'Game_Point1', UNDEF(0x0), FLOAT(-573.3759765625), UNDEF(0x0), FLOAT(151.0899658203125), UNDEF(0x0), FLOAT(613.747802734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(50), UNDEF(0x0), INT(50), UNDEF(0x0), INT(50), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41448), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41415), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41481), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41162), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(47.616607666015625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_05', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(544), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), FLOAT(119.16098022460938), UNDEF(0x0), FLOAT(542.405029296875), UNDEF(0x0), FLOAT(-248.06500244140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(440), UNDEF(0x0), INT(440), UNDEF(0x0), INT(440), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41258), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), INT(545), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), INT(-780), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41273), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(95), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(55.99981689453125), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41258), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41281), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_06', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_1_06', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(544), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), FLOAT(177.13995361328125), UNDEF(0x0), FLOAT(396.9158935546875), UNDEF(0x0), FLOAT(-608.31396484375), UNDEF(0x0), FLOAT(346.0), UNDEF(0x0), FLOAT(-17.600997924804688), UNDEF(0x0), FLOAT(0.6329998970031738), UNDEF(0x0), INT(200), UNDEF(0x0), INT(20), UNDEF(0x0), INT(200), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(50), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40431), UNDEF(0x0), 'Executing short-term save and limited regression of', UNDEF(0x0), INT(10), UNDEF(0x0), 'Zemurian space-time.', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(70), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(75), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(77), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(79), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), INT(547), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(547), UNDEF(0x0), FLOAT(13.793998718261719), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-47.6669921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(157), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(17), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(18), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(19), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(20), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(21), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(22), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(23), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(24), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(17), UNDEF(0x0), 'Game_Point3', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), 'Game_Point4', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), 'Game_Point5', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), 'Game_Point6', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), 'Game_Point7', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), 'Game_Point8', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), 'Game_Point9', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(24), UNDEF(0x0), 'Game_Point10', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41402), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41177), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(170), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.66636657714844), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(547), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_01', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_02', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_03', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_06', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_4b', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.33299994468688965), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(9067), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'chr5001_c49', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'chr5001_c49', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_01', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_02', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_03', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_06', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_4b', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'AniEv_04_14_08_1_01b', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'AniEv_04_14_08_1_01c', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'g06etc01g', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'ef_obj_b026', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'equ0301', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chrx010', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), 'event/ev3my04_14_08_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), 'event/ev3my04_14_08_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), 'event/ev3my04_14_08_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), 'event/ev3my04_14_08_03', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), 'event/ev3my04_14_08_04', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), 'event/ev3my04_14_08_05', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), 'event/ev3my04_14_08_06', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), 'event/ev3my04_14_08_07', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), 'event/ev3my04_14_08_08', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3050), UNDEF(0x0), 'event/ev3my04_14_08_09', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), 'battle/scrl07', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), 'battle/scrl10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), 'battle/scrl09', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3074), UNDEF(0x0), 'battle/scrl02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3076), UNDEF(0x0), 'event/ev3my04_14_08_30', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evmd40_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_00', UNDEF(0x0), 'ev_04_14_08_1_00', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_00b', UNDEF(0x0), 'ev_04_14_08_1_00b', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_01', UNDEF(0x0), 'ev_04_14_08_1_01', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_01b', UNDEF(0x0), 'ev_04_14_08_1_01b', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_01c', UNDEF(0x0), 'ev_04_14_08_1_01c', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_02', UNDEF(0x0), 'ev_04_14_08_1_02', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_03', UNDEF(0x0), 'ev_04_14_08_1_03', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_04', UNDEF(0x0), 'ev_04_14_08_1_04', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_05', UNDEF(0x0), 'ev_04_14_08_1_05', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_06', UNDEF(0x0), 'ev_04_14_08_1_06', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_1_4b', UNDEF(0x0), 'ev_04_14_08_1_4b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vis3_5000', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'vis3_5001', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'vis3_5002', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'vis3_5003', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'vis3_5004', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'vis3_5005', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'vis3_5006', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), 'vis3_5007', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), 'vis3_5008', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(1020), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(370000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), 'vis3_5101', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), 'vis3_5102', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0), 'vis3_5104', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0), 'vis3_5105', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_5107', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), 'vis3_5108', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), 'vis3_5109', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), 'vis3_5110', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), 'vis3_5112', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'chr5001_c49', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(265), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_00', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), 'Game_Point', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), INT(571), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(130), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(210), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.500175476074219), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_00b', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41620), UNDEF(0x0), FLOAT(-16.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(55), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(110), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.533660888671875), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_1_01', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), 'Game_Point', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), INT(546), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Center_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3076), UNDEF(0x0), INT(575), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(575), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Head', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(575), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41044), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41366), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(70), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(575), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), INT(570), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(-0.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3050), UNDEF(0x0), INT(549), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(549), UNDEF(0x0), INT(116), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(6), UNDEF(0x0), INT(-13), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0), 'Right_eye', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3050), UNDEF(0x0), INT(16), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), INT(116), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(13), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0), 'Left_eye', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(549), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(6.090000152587891), UNDEF(0x0), FLOAT(1.11899995803833), UNDEF(0x0), FLOAT(5.340000152587891), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_01b', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(116), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_1_01b', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.567001342773438), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(80), UNDEF(0x0), INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_01c', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(116), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_1_01c', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41158), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(549), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(549), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(116), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), 'So pretty...', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40354), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(24.56696319580078), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(549), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(265), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_02', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_1_02', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Center_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3074), UNDEF(0x0), INT(573), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41620), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), '???', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40362), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(55), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.900245666503906), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Center_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_03', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_1_03', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(39), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(45), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40363), UNDEF(0x0), '<C4>Five, four, three...', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.28349304199219), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_04', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40430), UNDEF(0x0), '<C4>Two, one...', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(800), UNDEF(0x0), INT(1100), UNDEF(0x0), INT(144), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40364), UNDEF(0x0), '<C4>Zero. Grand Reset, rebuild.', UNDEF(0x0), INT(10), UNDEF(0x0), '<C8>Zero. Grand Reset, activate.', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(3), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1920), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1080), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1920), UNDEF(0x0), INT(1080), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'Game_Point', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_1_4b', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_4b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41120), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41147), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(230), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40365), UNDEF(0x0), '<C4>Regressing space-time to aftermath of Great', UNDEF(0x0), INT(10), UNDEF(0x0), 'Collapse: Septian Calendar Year 0.', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(330), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(405), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), 'Game_Point1', UNDEF(0x0), FLOAT(-573.3759765625), UNDEF(0x0), FLOAT(151.0899658203125), UNDEF(0x0), FLOAT(613.747802734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(50), UNDEF(0x0), INT(50), UNDEF(0x0), INT(50), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41448), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41415), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41481), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41162), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(47.616607666015625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_05', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(544), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), FLOAT(119.16098022460938), UNDEF(0x0), FLOAT(542.405029296875), UNDEF(0x0), FLOAT(-248.06500244140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(440), UNDEF(0x0), INT(440), UNDEF(0x0), INT(440), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41258), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), INT(545), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), INT(-780), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41273), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(95), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(55.99981689453125), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41258), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41281), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_1_06', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_1_06', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(544), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), FLOAT(177.13995361328125), UNDEF(0x0), FLOAT(396.9158935546875), UNDEF(0x0), FLOAT(-608.31396484375), UNDEF(0x0), FLOAT(346.0), UNDEF(0x0), FLOAT(-17.600997924804688), UNDEF(0x0), FLOAT(0.6329998970031738), UNDEF(0x0), INT(200), UNDEF(0x0), INT(20), UNDEF(0x0), INT(200), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(50), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40431), UNDEF(0x0), 'Executing short-term save and limited regression of', UNDEF(0x0), INT(10), UNDEF(0x0), 'Zemurian space-time.', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(70), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(75), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(77), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(79), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), INT(547), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(547), UNDEF(0x0), FLOAT(13.793998718261719), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-47.6669921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(157), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(17), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(18), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(19), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(20), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(21), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(22), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(23), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(24), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(17), UNDEF(0x0), 'Game_Point3', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), 'Game_Point4', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), 'Game_Point5', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), 'Game_Point6', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), 'Game_Point7', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), 'Game_Point8', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), 'Game_Point9', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(24), UNDEF(0x0), 'Game_Point10', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41402), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41177), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(170), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.66636657714844), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(547), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_01', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_02', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_03', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_06', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_1_4b', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.33299994468688965), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

#Instructions MayaEvent04_14_08_1

    CallFunction("chr_is_exist", [INT(40611)])
    JumpWhenFalse("Loc_8", LoadResult(0))
    CallFunction("chr_set_flag", [INT(40611), INT(1)])

    Label("Loc_8")

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JumpWhenFalse("Loc_9", LoadVar("PARAM_1"))
    CallFunction("EVENT_BEGIN", [INT(9067)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_create", [INT(40321), 'chr5001_c49', '', INT(0)])
    CallFunction("chr_create", [INT(116), 'chr5311', '', INT(0)])
    CallFunction("chr_change_skin", [INT(40321), 'chr5001_c49', INT(0)])
    CallFunction("event_entry_chr", [INT(40321), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(116), INT(0), INT(0)])

    Label("Loc_9")

    JumpWhenFalse("Loc_10", LoadVar("PARAM_0"))
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_1_01'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_1_02'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_1_03'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_1_06'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_1_4b'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(116), 'AniEv_04_14_08_1_01b'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(116), 'AniEv_04_14_08_1_01c'])
    CallFunction("chr_create", [INT(40601), 'g06etc01g', '', or1(or1(INT(2), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40602), 'ef_obj_b026', '', or1(or1(INT(2), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40801), 'equ0301', '', or1(or1(INT(2), INT(8)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chrx010', '', or1(or1(INT(2), INT(8)), INT(16))])
    CallFunction("effect_load", [INT(65535), INT(3041), 'event/ev3my04_14_08_00', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3042), 'event/ev3my04_14_08_01', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3043), 'event/ev3my04_14_08_02', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3044), 'event/ev3my04_14_08_03', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3045), 'event/ev3my04_14_08_04', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3046), 'event/ev3my04_14_08_05', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3047), 'event/ev3my04_14_08_06', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3048), 'event/ev3my04_14_08_07', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3049), 'event/ev3my04_14_08_08', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3050), 'event/ev3my04_14_08_09', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3071), 'battle/scrl07', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3072), 'battle/scrl10', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3073), 'battle/scrl09', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3074), 'battle/scrl02', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3076), 'event/ev3my04_14_08_30', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evmd40_00', INT(1)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_1_00', 'ev_04_14_08_1_00', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_1_00b', 'ev_04_14_08_1_00b', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_1_01', 'ev_04_14_08_1_01', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_1_01b', 'ev_04_14_08_1_01b', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_1_01c', 'ev_04_14_08_1_01c', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_1_02', 'ev_04_14_08_1_02', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_1_03', 'ev_04_14_08_1_03', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_1_04', 'ev_04_14_08_1_04', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_1_05', 'ev_04_14_08_1_05', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_1_06', 'ev_04_14_08_1_06', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_1_4b', 'ev_04_14_08_1_4b', INT(1)])
    CallFunction("portrait_create", [INT(0), 'vis3_5000', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(1), 'vis3_5001', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(2), 'vis3_5002', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(3), 'vis3_5003', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(4), 'vis3_5004', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(5), 'vis3_5005', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(6), 'vis3_5006', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(7), 'vis3_5007', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(8), 'vis3_5008', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("end_async", [])

    Label("Loc_10")

    JumpWhenFalse("Loc_11", or2(equal(LoadVar("PARAM_1"), INT(0)), equal(LoadVar("PARAM_0"), INT(1))))
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_11")

    JumpWhenFalse("Loc_12", LoadVar("PARAM_1"))
    CallFunction("SOUND_PLAY_BGM", [INT(1020), INT(4), INT(0), FLOAT(0.0), INT(370000), INT(0), INT(244)])

    Label("Loc_12")

    CallFunction("portrait_create", [INT(26), 'vis3_5101', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(27), 'vis3_5102', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(28), 'vis3_5104', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(29), 'vis3_5105', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(30), 'vis3_5107', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(31), 'vis3_5108', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(21), 'vis3_5109', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(22), 'vis3_5110', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(23), 'vis3_5112', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("fade_in", [INT(0), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(1), INT(1), INT(2)])
    CallFunction("chr_set_shadow_dir", [FLOAT(0.5), INT(-1), INT(-1)])
    CallFunction("chr_reset_light_rot", [INT(-1)])
    CallFunction("map_change_env", [INT(6)])
    JumpWhenFalse("Loc_13", equal(LoadVar("PARAM_1"), INT(0)))
    CallFunction("chr_change_skin", [INT(40321), 'chr5001_c49', INT(0)])

    Label("Loc_13")

    CallFunction("chr_face", [INT(40321), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    CallFunction("chr_face", [INT(116), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    CallFunction("chr_set_flag", [INT(40321), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(116), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(40601), or1(or1(or1(INT(4), INT(2)), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(40602), or1(or1(or1(INT(4), INT(2)), INT(8)), INT(16))])
    CallFunction("event_maya_scene_attach_camera", ['gameCamera', INT(0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(40321), 'Game_Point', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(116), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(40601), 'Game_Point1', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(40602), 'Game_Point2', INT(0)])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(0), INT(265), INT(0)])
    CallFunction("start_timer", [])
    AssignVar("VAR_3", 'カット00_蕾を映す遠景')
    POP2(1)
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(40124), FLOAT(-10.0), INT(2), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("fade_in", [INT(1), INT(1), INT(0), INT(2)])
    CallFunction("chr_set_flag", [INT(40321), INT(2)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_1_00', INT(0)])
    CallFunction("chr_play_animeclip", [LoadVar("VAR_2"), 'wait', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3041), INT(540), INT(128), FLOAT(3.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(540), 'Game_Point', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), or1(INT(3), INT(256)), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3072), INT(571), INT(128), FLOAT(3.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(571), INT(0), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), FLOAT(1.1999998092651367), INT(1), INT(1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(571), FLOAT(0.75), FLOAT(0.0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(40), INT(0)])
    CallFunction("portrait_show", [INT(0)])
    CallFunction("portrait_set_alpha", [INT(0), INT(0), INT(0), INT(0)])
    CallFunction("portrait_set_alpha", [INT(0), INT(1), FLOAT(0.5999999046325684), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(115), INT(0)])
    CallFunction("portrait_set_alpha", [INT(0), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(130), INT(0)])
    CallFunction("portrait_hide", [INT(0)])
    CallFunction("portrait_show", [INT(26)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(140), INT(0)])
    CallFunction("portrait_show", [INT(1)])
    CallFunction("portrait_set_alpha", [INT(1), INT(0), INT(0), INT(0)])
    CallFunction("portrait_set_alpha", [INT(1), INT(1), FLOAT(0.5), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(210), INT(0)])
    CallFunction("portrait_set_alpha", [INT(1), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("wait_timer", [FLOAT(9.500175476074219)])
    CallFunction("portrait_hide", [INT(1)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'カット00_蕾を映す中景 ')
    POP2(2)
    CallFunction("sound_stop_se", [INT(40124), FLOAT(0.2999999523162842)])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait_capture", [])
    CallFunction("effect_stop", [INT(65535), INT(571), INT(0), FLOAT(0.0)])
    CallFunction("effect_play", [INT(65535), INT(3073), INT(572), INT(128), FLOAT(3.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(572), INT(0), FLOAT(-0.75), INT(0), INT(0), INT(0), INT(-10), INT(1), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_1_00b', INT(0)])
    CallFunction("chr_play_animeclip", [LoadVar("VAR_2"), 'wait', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("sound_play_se", [INT(41620), FLOAT(-16.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(55), INT(0)])
    CallFunction("portrait_show", [INT(2)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(110), INT(0)])
    CallFunction("portrait_hide", [INT(26)])
    CallFunction("portrait_show", [INT(27)])
    CallFunction("wait_timer", [FLOAT(13.533660888671875)])
    CallFunction("effect_stop", [INT(65535), INT(540), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(572), INT(0), FLOAT(0.0)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'カット01_蕾から顕現するアニエス ')
    POP2(2)
    CallFunction("chr_reset_flag", [INT(40321), INT(2)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_1_01', INT(0)])
    Command("SetAnimation", [INT(40321), INT(2), 'AniEv_04_14_08_1_01', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(40321), INT(1), INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3042), INT(541), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(541), 'Game_Point', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), or1(INT(3), INT(256)), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3047), INT(546), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(546), INT(40321), INT(0), FLOAT(0.1499999761581421), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'Center_Point', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_play", [INT(65535), INT(3076), INT(575), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(575), INT(40321), INT(0), INT(0), FLOAT(0.09999999403953552), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'Head', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_set_alpha", [INT(65535), INT(575), FLOAT(0.75), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41044), FLOAT(-12.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41366), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(30), INT(0)])
    CallFunction("portrait_hide", [INT(2)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(60), INT(0)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(-2.0), INT(1), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(70), INT(0)])
    CallFunction("portrait_show", [INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(80), INT(0)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-8.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("wait_timer", [subtract(FLOAT(19.867027282714844), divide(INT(20), FLOAT(30.0)))])
    CallFunction("effect_stop", [INT(65535), INT(541), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(575), INT(0), FLOAT(0.0)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'カット01b_ユメを映す遠景 ')
    POP2(2)
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("screen_dof_set_enable", [INT(1)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(15.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_chr", [INT(116), 'Head', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [FLOAT(1.0), FLOAT(5.0), FLOAT(0.0), INT(3)])
    CallFunction("effect_play", [INT(65535), INT(3071), INT(570), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(570), INT(2), FLOAT(-0.75), INT(0), INT(0), INT(0), INT(0), INT(2), INT(2), INT(2)])
    CallFunction("effect_set_alpha", [INT(65535), INT(570), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(570), FLOAT(0.7999999523162842), FLOAT(1.5), INT(2)])
    CallFunction("effect_play", [INT(65535), INT(3050), INT(549), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(549), INT(116), INT(0), FLOAT(-0.0009999996982514858), FLOAT(0.0009999996982514858), INT(6), INT(-13), INT(0), FLOAT(1.049999713897705), FLOAT(1.049999713897705), FLOAT(1.049999713897705), 'Right_eye', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_play", [INT(65535), INT(3050), INT(16), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(16), INT(116), INT(0), FLOAT(-0.0009999996982514858), FLOAT(0.0009999996982514858), INT(-6), INT(13), INT(0), FLOAT(1.049999713897705), FLOAT(1.049999713897705), FLOAT(1.049999713897705), 'Left_eye', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_set_alpha", [INT(65535), INT(549), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(16), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_reset_flag", [INT(40801), INT(2)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(6.090000152587891), FLOAT(1.11899995803833), FLOAT(5.340000152587891), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40801), FLOAT(90.0), FLOAT(50.0), FLOAT(0.0)])
    CallFunction("chr_create_joint_controller", [INT(40801), 'world'])
    CallFunction("chr_set_joint_scl", [INT(40801), 'world', FLOAT(1.5), FLOAT(1.5), FLOAT(1.5), INT(0), FLOAT(0.19999998807907104), INT(3)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(500), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(500), INT(40801), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_1_01b', INT(0)])
    Command("SetAnimation", [INT(116), INT(2), 'AniEv_04_14_08_1_01b', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(116), INT(15), INT(1)])
    CallFunction("portrait_hide", [INT(27)])
    CallFunction("portrait_show", [INT(28)])
    CallFunction("chr_wait_animeclip_frame", [INT(116), INT(10), INT(0)])
    CallFunction("portrait_hide", [INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(116), INT(40), INT(0)])
    CallFunction("portrait_show", [INT(4)])
    CallFunction("wait_timer", [FLOAT(21.567001342773438)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("chr_release", [INT(40801)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'カット01c_ユメ「キレイ……」 ')
    POP2(2)
    CallFunction("effect_set_transform", [INT(65535), INT(570), INT(2), INT(0), INT(0), INT(0), INT(0), INT(0), INT(2), INT(2), INT(2)])
    CallFunction("chr_set_light_rot", [INT(80), INT(151), FLOAT(0.0), INT(0), INT(-1)])
    CallFunction("chr_set_shadow_dir", [INT(-1), FLOAT(-0.5), INT(-1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_1_01c', INT(0)])
    Command("SetAnimation", [INT(116), INT(2), 'AniEv_04_14_08_1_01c', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(116), INT(15), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [INT(116), INT(20), INT(0)])
    CallFunction("sound_play_se", [INT(41158), FLOAT(-20.0), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(116), INT(26), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(549), FLOAT(0.25), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(16), FLOAT(0.25), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(549), FLOAT(0.0), FLOAT(0.3999999761581421), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(16), FLOAT(0.0), FLOAT(0.3999999761581421), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(116), INT(40), INT(0)])
    Command("Cmd_text_06", [INT(116), INT(14), INT(15), 'Tão bonito...', INT(11), INT(40354)])
    CallFunction("chr_wait_animeclip_frame_from_end", [INT(116), INT(5), INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_timer", [FLOAT(24.56696319580078)])
    CallFunction("portrait_hide", [INT(4)])
    CallFunction("chr_set_shadow_dir", [FLOAT(0.5), INT(-1), INT(-1)])
    CallFunction("chr_reset_light_rot", [INT(-1)])
    CallFunction("effect_stop", [INT(65535), INT(570), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(549), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(16), INT(0), FLOAT(0.0)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'カット02_見上げるアニエス ')
    POP2(2)
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(0), INT(265), INT(0)])
    CallFunction("chr_reset_flag", [INT(40321), INT(2)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_1_02', INT(0)])
    Command("SetAnimation", [INT(40321), INT(2), 'AniEv_04_14_08_1_02', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(40321), INT(1), INT(1)])
    CallFunction("effect_set_speed", [INT(65535), INT(546), FLOAT(0.25), INT(0), INT(0)])
    CallFunction("effect_attach_chr", [INT(65535), INT(546), INT(40321), INT(0), FLOAT(0.3999999761581421), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'Center_Point', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_play", [INT(65535), INT(3074), INT(573), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(573), INT(0), INT(1), INT(0), INT(0), INT(0), INT(180), INT(1), FLOAT(0.5), INT(1)])
    CallFunction("sound_play_se", [INT(41620), FLOAT(-20.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(5.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_chr", [INT(40321), 'Head', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [FLOAT(1.0), FLOAT(5.0), FLOAT(0.0), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(8), INT(0)])
    CallFunction("chr_set_display_name", [INT(40321), '???'])
    Command("Cmd_text_06", [INT(40321), INT(14), INT(15), INT(11), INT(40362), '...'])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(30), INT(0)])
    CallFunction("portrait_show", [INT(5)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(55), INT(0)])
    CallFunction("portrait_hide", [INT(28)])
    CallFunction("portrait_show", [INT(29)])
    CallFunction("wait_timer", [FLOAT(27.900245666503906)])
    CallFunction("effect_set_speed", [INT(65535), INT(546), INT(1), INT(0), INT(0)])
    CallFunction("effect_attach_chr", [INT(65535), INT(546), INT(40321), INT(0), FLOAT(0.1499999761581421), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'Center_Point', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_stop", [INT(65535), INT(573), INT(0), FLOAT(0.0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'カット03_空に浮かぶレーギャルン ')
    POP2(2)
    CallFunction("chr_reset_flag", [INT(40321), INT(2)])
    CallFunction("chr_set_flag", [INT(40601), INT(2)])
    CallFunction("chr_reset_flag", [INT(40602), INT(2)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(1.0), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_alpha", [INT(40602), INT(1), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(40124), FLOAT(-6.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3073), INT(572), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(572), INT(0), FLOAT(-0.5), INT(0), INT(0), INT(0), INT(-10), FLOAT(1.1999998092651367), FLOAT(1.5), INT(1)])
    CallFunction("effect_set_color", [INT(65535), INT(572), FLOAT(1.0), FLOAT(0.75), FLOAT(0.75), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(572), FLOAT(0.75), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_1_03', INT(0)])
    Command("SetAnimation", [INT(40321), INT(2), 'AniEv_04_14_08_1_03', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(40321), INT(1), INT(1)])
    CallFunction("sound_get_voice_language", [])
    JumpWhenFalse("Loc_14", equal(LoadResult(0), INT(1)))
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(39), INT(0)])
    JUMP('Loc_15')

    Label("Loc_14")

    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(45), INT(0)])

    Label("Loc_15")

    Command("Cmd_text_08", [INT(65535), INT(19), INT(11), INT(40363), '<C4>Cinco, quatro, três...'])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(90), INT(0)])
    CallFunction("portrait_hide", [INT(29)])
    CallFunction("portrait_show", [INT(30)])
    CallFunction("chr_wait_animeclip_frame_from_end", [INT(40321), INT(10), INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("chr_wait_animeclip_frame_from_end", [INT(40321), INT(30), INT(0)])
    CallFunction("portrait_hide", [INT(5)])
    CallFunction("chr_wait_animeclip_frame_from_end", [INT(40321), INT(6), INT(0)])
    CallFunction("fade_out", [divide(INT(6), FLOAT(30.0)), INT(0), FLOAT(1.0), INT(2)])
    CallFunction("sound_stop_se", [INT(40124), INT(1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("map_change_env", [INT(8)])
    CallFunction("wait_timer", [FLOAT(33.28349304199219)])
    CallFunction("effect_stop", [INT(65535), INT(572), INT(0), FLOAT(0.0)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'カット04_レーギャルンがカウント ')
    POP2(2)
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(40601), INT(1), INT(1), INT(1), INT(0), INT(3), INT(0)])
    CallFunction("chr_set_flag", [INT(40321), INT(2)])
    CallFunction("chr_reset_flag", [INT(40601), INT(2)])
    CallFunction("chr_set_flag", [INT(40602), INT(2)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(2)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(30.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(2.0), INT(1), INT(3)])
    CallFunction("sound_play_se", [INT(41125), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42158), FLOAT(-20.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [divide(INT(15), FLOAT(30.0)), INT(0), INT(0), INT(2)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_1_04', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniWait', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(15), INT(0)])
    Command("Cmd_text_08", [INT(65535), INT(19), INT(11), INT(40430), '<C4>Dois, um...'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(100), INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("mes_coordinate", [subtract(divide(INT(1920), INT(2)), INT(250)), INT(800), INT(1100), INT(144)])
    Command("Cmd_text_08", [INT(65535), INT(19), INT(11), INT(40364), '<C4>Zero. Grande Reset, reconstruir.', INT(10), '<C8>Zero. Grande Reset, ativar.'])
    CallFunction("chr_reset_flag", [INT(40321), INT(2)])
    CallFunction("ui_create_cutin", [INT(10), INT(3), INT(8)])
    CallFunction("ui_cutin_add_chr", [INT(10), INT(40321)])
    CallFunction("ui_set_cutin_vertex", [INT(10), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [INT(10), INT(1), INT(1920), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [INT(10), INT(2), INT(0), INT(1080), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [INT(10), INT(3), INT(1920), INT(1080), FLOAT(0.0), INT(0)])
    CallFunction("ui_open_cutin", [INT(10), FLOAT(0.0)])
    CallFunction("ui_set_cutin_back_color", [INT(10), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(30.0), FLOAT(0.2999999523162842), INT(3)])
    CallFunction("event_maya_scene_set_camera", [INT(8), INT(1)])
    CallFunction("event_maya_scene_attach_camera", ['gameCamera', INT(1), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(40321), 'Game_Point', INT(1)])
    CallFunction("event_maya_scene_set_origin", [INT(40321), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1)])
    Command("SetAnimation", [INT(40321), INT(2), 'AniEv_04_14_08_1_4b', INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_1_4b', INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(40321), INT(1), INT(1)])
    CallFunction("ui_set_cutin_alpha", [INT(10), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_alpha", [INT(10), FLOAT(0.5), FLOAT(0.5), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(120), INT(0)])
    CallFunction("portrait_hide", [INT(30)])
    CallFunction("portrait_show", [INT(31)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(80), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(542), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(542), INT(0), FLOAT(-0.19999998807907104), INT(0), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367)])
    CallFunction("effect_set_alpha", [INT(65535), INT(542), FLOAT(0.75), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41120), FLOAT(-1.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41147), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame_from_end", [INT(40321), INT(12), INT(0)])
    CallFunction("ui_set_cutin_alpha", [INT(10), FLOAT(0.0), FLOAT(0.3999999761581421), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(542), FLOAT(0.0), FLOAT(0.3999999761581421), INT(0)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(0.0), FLOAT(0.2999999523162842), INT(3)])
    CallFunction("chr_wait_animeclip", [INT(40321), INT(0)])
    CallFunction("event_maya_scene_detach_chr", [INT(40321), INT(1)])
    CallFunction("event_maya_scene_detach_camera", [INT(1), INT(0)])
    CallFunction("event_maya_scene_set_camera", [INT(-1), INT(1)])
    CallFunction("event_maya_scene_release", [INT(1)])
    CallFunction("ui_close_cutin", [INT(10), FLOAT(0.0)])
    CallFunction("chr_set_flag", [INT(40321), INT(2)])
    CallFunction("event_maya_scene_detach_camera", [INT(0), INT(0)])
    CallFunction("event_maya_scene_attach_camera", ['gameCamera', INT(0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(40321), 'Game_Point', INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("portrait_show", [INT(6)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(230), INT(0)])
    CallFunction("mes_coordinate", [INT(-1), subtract(divide(INT(1080), INT(2)), INT(100)), INT(-1), INT(-1)])
    Command("Cmd_text_08", [INT(65535), INT(19), INT(11), INT(40365), '<C4>Regredindo espaço-tempo para rescaldo do Grande', INT(10), 'Colapso: Ano 0 do Calendário Septiano.'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(330), INT(0)])
    CallFunction("portrait_hide", [INT(31)])
    CallFunction("portrait_show", [INT(21)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(405), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3044), INT(543), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(543), 'Game_Point1', FLOAT(-573.3759765625), FLOAT(151.0899658203125), FLOAT(613.747802734375), INT(0), INT(0), INT(0), INT(50), INT(50), INT(50), or1(INT(3), INT(256)), INT(0)])
    CallFunction("sound_play_se", [INT(41448), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41415), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41481), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41162), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("portrait_hide", [INT(6)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_timer", [FLOAT(47.616607666015625)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'カット05_地上が赤く染まる ')
    POP2(2)
    CallFunction("chr_set_flag", [INT(40321), INT(2)])
    CallFunction("chr_set_flag", [INT(40601), INT(2)])
    CallFunction("chr_set_flag", [INT(40602), INT(2)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(1.0), FLOAT(0.0), INT(3)])
    CallFunction("effect_play", [INT(65535), INT(3073), INT(572), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(572), INT(0), FLOAT(-1.0), INT(0), INT(0), INT(0), INT(-10), FLOAT(1.1999998092651367), FLOAT(1.5), INT(1)])
    CallFunction("effect_set_color", [INT(65535), INT(572), FLOAT(1.0), FLOAT(0.75), FLOAT(0.75), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(572), FLOAT(0.75), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_1_05', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniWait', INT(-1), FLOAT(1.0), INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3045), INT(544), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(544), FLOAT(119.16098022460938), FLOAT(542.405029296875), FLOAT(-248.06500244140625), INT(0), INT(0), INT(0), INT(440), INT(440), INT(440)])
    CallFunction("effect_set_speed", [INT(65535), INT(544), FLOAT(0.75), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41258), FLOAT(-2.0), INT(0), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(20), INT(0)])
    CallFunction("portrait_show", [INT(7)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(80), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3046), INT(545), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(545), INT(-780), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("effect_set_speed", [INT(65535), INT(545), FLOAT(0.5), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41273), FLOAT(-6.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(42158), FLOAT(-10.0), FLOAT(0.5)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(95), INT(0)])
    CallFunction("portrait_hide", [INT(21)])
    CallFunction("portrait_show", [INT(22)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), subtract(INT(230), INT(22)), INT(0)])
    CallFunction("fade_out", [divide(INT(20), FLOAT(30.0)), INT(0), FLOAT(1.0), INT(2)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("portrait_hide", [INT(7)])
    CallFunction("effect_stop", [INT(65535), INT(544), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(545), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(572), INT(0), FLOAT(0.0)])
    CallFunction("map_change_env", [INT(6)])
    CallFunction("wait_timer", [FLOAT(55.99981689453125)])
    CallFunction("sound_stop_se", [INT(42158), FLOAT(0.2999999523162842)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'カット06_アニエスが７つの球を展開 ')
    POP2(2)
    CallFunction("chr_set_color", [INT(40601), multiply(INT(1), FLOAT(0.5999999046325684)), multiply(FLOAT(0.7999999523162842), FLOAT(0.5999999046325684)), multiply(FLOAT(0.5), FLOAT(0.5999999046325684)), INT(0), INT(3), INT(0)])
    CallFunction("chr_reset_flag", [INT(40321), INT(2)])
    CallFunction("chr_set_flag", [INT(40601), INT(2)])
    CallFunction("chr_reset_flag", [INT(40602), INT(2)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(2.0), FLOAT(0.0), INT(3)])
    CallFunction("sound_play_se", [INT(41258), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41281), FLOAT(-10.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [divide(INT(15), FLOAT(30.0)), INT(0), INT(0), INT(2)])
    CallFunction("effect_play", [INT(65535), INT(3073), INT(572), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(572), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.0), FLOAT(1.0), INT(1)])
    CallFunction("effect_set_color", [INT(65535), INT(572), FLOAT(1.0), FLOAT(0.75), FLOAT(0.75), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(572), FLOAT(0.2999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_1_06', INT(0)])
    Command("SetAnimation", [INT(40321), INT(2), 'AniEv_04_14_08_1_06', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(40321), INT(1), INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3045), INT(544), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(544), FLOAT(177.13995361328125), FLOAT(396.9158935546875), FLOAT(-608.31396484375), FLOAT(346.0), FLOAT(-17.600997924804688), FLOAT(0.6329998970031738), INT(200), INT(20), INT(200)])
    CallFunction("effect_set_speed", [INT(65535), INT(544), FLOAT(0.5999999046325684), INT(0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(544), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(544), FLOAT(1.5), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(544), FLOAT(0.0), INT(4), INT(0)])
    CallFunction("map_set_color", [FLOAT(0.5), INT(0), FLOAT(0.04999999701976776), INT(1), INT(1), INT(0)])
    CallFunction("chr_set_color", [INT(40602), INT(1), FLOAT(0.5), FLOAT(0.5), INT(1), INT(3), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(10), INT(0)])
    CallFunction("portrait_show", [INT(8)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(50), INT(0)])
    Command("Cmd_text_06", [INT(40321), INT(14), INT(15), INT(11), INT(40431), 'Executando salvamento de curto prazo e regressão limitada do', INT(10), 'espaço-tempo de Zemuria.'])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(60), INT(0)])
    CallFunction("portrait_hide", [INT(22)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(70), INT(0)])
    CallFunction("map_set_color", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(1), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("chr_set_color", [INT(40602), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.19999998807907104), INT(3), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(75), INT(0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), INT(1), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(77), INT(0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(1), INT(1), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(79), INT(0)])
    CallFunction("fade_in", [FLOAT(0.0), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(80), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3048), INT(547), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(547), FLOAT(13.793998718261719), FLOAT(0.0), FLOAT(-47.6669921875), INT(0), INT(-1), INT(0), INT(10), INT(10), INT(10)])
    CallFunction("sound_play_se", [INT(41050), FLOAT(-5.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41082), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("map_set_color", [FLOAT(0.5), INT(0), FLOAT(0.04999999701976776), INT(1), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("chr_set_color", [INT(40602), FLOAT(0.5), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552), FLOAT(0.19999998807907104), INT(3), INT(0)])
    CallFunction("pad_vibrate", [FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(157), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(17), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(18), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(19), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(20), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(21), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(22), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(23), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(24), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(17), 'Game_Point3', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(18), 'Game_Point4', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(19), 'Game_Point5', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(20), 'Game_Point6', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(21), 'Game_Point7', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(22), 'Game_Point8', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(23), 'Game_Point9', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(24), 'Game_Point10', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(18), multiply(FLOAT(0.125), INT(1)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(19), multiply(FLOAT(0.125), INT(2)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(20), multiply(FLOAT(0.125), INT(3)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(21), multiply(FLOAT(0.125), INT(4)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(22), multiply(FLOAT(0.125), INT(5)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(23), multiply(FLOAT(0.125), INT(6)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(24), multiply(FLOAT(0.125), INT(7)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41402), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41177), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("portrait_hide", [INT(8)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(170), INT(0)])
    CallFunction("portrait_show", [INT(23)])
    CallFunction("chr_wait_animeclip_frame_from_end", [INT(40321), INT(10), INT(0)])
    CallFunction("fade_out", [divide(INT(10), FLOAT(30.0)), INT(0), FLOAT(1.0), INT(2)])
    CallFunction("wait_timer", [FLOAT(63.66636657714844)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("portrait_hide", [INT(23)])
    CallFunction("effect_stop", [INT(65535), INT(17), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(18), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(19), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(20), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(21), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(22), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(23), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(24), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(546), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(547), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(572), INT(0), FLOAT(0.0)])
    CallFunction("chr_set_color", [INT(40602), INT(1), INT(1), INT(1), INT(0), INT(3), INT(0)])
    CallFunction("event_maya_scene_detach_camera", [INT(0), INT(0)])
    CallFunction("event_maya_scene_detach_chr", [INT(40321), INT(0)])
    CallFunction("event_maya_scene_detach_chr", [INT(40601), INT(0)])
    CallFunction("event_maya_scene_detach_chr", [INT(40602), INT(0)])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(40321), or1(or1(INT(8), INT(16)), INT(2))])
    CallFunction("chr_release_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_1_01'])
    CallFunction("chr_release_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_1_02'])
    CallFunction("chr_release_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_1_03'])
    CallFunction("chr_release_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_1_06'])
    CallFunction("chr_release_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_1_4b'])
    CallFunction("chr_face", [INT(40321), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    Command("SetAnimation", [INT(40321), INT(2), 'DefaultFace', INT(0)])
    CallFunction("screen_dof_set_focus_range", [INT(0), INT(10), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(0)])
    CallFunction("map_set_color", [INT(1), INT(1), INT(1), INT(1), INT(0), INT(0)])
    CallFunction("portrait_release", [INT(0)])
    CallFunction("portrait_release", [INT(1)])
    CallFunction("portrait_release", [INT(2)])
    CallFunction("portrait_release", [INT(3)])
    CallFunction("portrait_release", [INT(4)])
    CallFunction("portrait_release", [INT(5)])
    CallFunction("portrait_release", [INT(6)])
    CallFunction("portrait_release", [INT(7)])
    CallFunction("portrait_release", [INT(8)])
    CallFunction("portrait_release", [INT(26)])
    CallFunction("portrait_release", [INT(27)])
    CallFunction("portrait_release", [INT(28)])
    CallFunction("portrait_release", [INT(29)])
    CallFunction("portrait_release", [INT(30)])
    CallFunction("portrait_release", [INT(31)])
    CallFunction("portrait_release", [INT(21)])
    CallFunction("portrait_release", [INT(22)])
    CallFunction("portrait_release", [INT(23)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'タイマー終了 ')
    POP2(2)
    JumpWhenFalse("Loc_16", LoadVar("PARAM_1"))
    CallFunction("stop_timer", [])
    CallFunction("effect_release", [INT(65535), INT(3042), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3043), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3044), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3045), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3046), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3049), INT(0)])
    CallFunction("fade_in", [FLOAT(0.33299994468688965), INT(0), INT(0), INT(2)])
    CallFunction("chr_release", [INT(116)])
    CallFunction("chr_release", [INT(40601)])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("SelectScene", [INT(0)])

    Label("Loc_16")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x33000
    set_current_function("MayaEvent04_14_08_2")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(9068), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5502', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c15', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002_c15', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003_c15', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'ef_obj_b026', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chrx010', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), 'event/ev3my04_14_08_08', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), 'battle/scrl07', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), 'battle/scrl10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), 'battle/scrl09', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3074), UNDEF(0x0), 'battle/scrl02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_2_07', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_2_08', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_2_10', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), 'chr0500', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), 'chr0501b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'chr0502', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), 'chr0503a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), 'chr0503b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), 'chr0510', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), 'chr0513_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), 'chr0520_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), 'chr0532a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), 'chr0610', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), 'chr0705', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), 'chr0715', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), 'chr5409', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), 'chr5502', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), 'chr5503', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), 'chr5513_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), 'chr5513a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), 'chr5541b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), 'chr5570b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), 'chr5601', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), 'chr5670b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), 'chr5675a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), 'chr5705a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), 'chr5735_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_2_07', UNDEF(0x0), 'ev_04_14_08_2_07', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_2_08', UNDEF(0x0), 'ev_04_14_08_2_08', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_2_09', UNDEF(0x0), 'ev_04_14_08_2_09', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_2_10', UNDEF(0x0), 'ev_04_14_08_2_10', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'vis3_5009', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'vis3_5010', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'vis3_5011', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), 'vis3_5012', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3051), UNDEF(0x0), 'event/ev3my04_14_08_10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3052), UNDEF(0x0), 'event/ev3my04_14_08_11', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), 'event/ev3my04_14_08_12', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3054), UNDEF(0x0), 'event/ev3my04_14_08_13', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3055), UNDEF(0x0), 'event/ev3my04_14_08_14', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3065), UNDEF(0x0), 'event/ev3my04_14_08_24', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3075), UNDEF(0x0), 'battle/scrl01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(1020), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), 'vis3_5112', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), 'vis3_5113', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0), 'vis3_5114', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), 'vis3_5115', UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), FLOAT(-3.119999885559082), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), FLOAT(-1.9730000495910645), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(181.75897216796875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-3.7159996032714844), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(180.19696044921875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), FLOAT(-1.934000015258789), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(180.135986328125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), FLOAT(-1.4579997062683105), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(180.2349853515625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), FLOAT(1.360999584197998), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(158.49298095703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), FLOAT(2.119999885559082), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(151.61700439453125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), FLOAT(-13.489997863769531), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(197.78399658203125), UNDEF(0x0), FLOAT(319.43798828125), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), FLOAT(-1.61899995803833), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.657958984375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), FLOAT(-0.8190000057220459), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.5159912109375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), FLOAT(-2.106999397277832), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.07696533203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), FLOAT(0.23100000619888306), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(156.95794677734375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), FLOAT(0.340999960899353), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(175.04400634765625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), FLOAT(-2.2129993438720703), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(176.4599609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), FLOAT(-2.0920000076293945), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(178.23699951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), FLOAT(-0.8829998970031738), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(174.802001953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), FLOAT(2.0989999771118164), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(165.6619873046875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), FLOAT(-1.5639996528625488), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(177.70196533203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), FLOAT(0.0019999993965029716), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(177.7259521484375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), FLOAT(-3.5809993743896484), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.4219970703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), FLOAT(-0.44499993324279785), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(168.41400146484375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), FLOAT(-0.24299997091293335), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(172.7099609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), FLOAT(-1.0239996910095215), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(167.63800048828125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(193.64398193359375), UNDEF(0x0), FLOAT(-120.26199340820312), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'Game_Point1', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42018), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42012), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3074), UNDEF(0x0), INT(573), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(150), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(61), UNDEF(0x0), INT(111), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_2_07', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachPhone', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_2_07', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), FLOAT(-0.48399996757507324), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(182.59100341796875), UNDEF(0x0), FLOAT(319.4339599609375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15007), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01185', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(40455), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(56), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), INT(4), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(70), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3065), UNDEF(0x0), INT(564), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(564), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(-0.023999996483325958), UNDEF(0x0), FLOAT(1.4470000267028809), UNDEF(0x0), FLOAT(0.43199992179870605), UNDEF(0x0), FLOAT(371.77392578125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41411), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(89), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(564), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3065), UNDEF(0x0), INT(564), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(564), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(-0.20999997854232788), UNDEF(0x0), FLOAT(1.2779998779296875), UNDEF(0x0), FLOAT(0.2659999132156372), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3051), UNDEF(0x0), INT(550), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(550), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(100), UNDEF(0x0), FLOAT(-42.33399963378906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), INT(571), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), FLOAT(0.23100000619888306), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(156.95794677734375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), FLOAT(2.0989999771118164), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(165.6619873046875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15011), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01190', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15016), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01191', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15019), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15009), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_2_08', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_2_08', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3052), UNDEF(0x0), INT(551), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(-0.7579998970031738), UNDEF(0x0), FLOAT(274.198974609375), UNDEF(0x0), FLOAT(-119.44497680664062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(30), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41044), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41121), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(-0.7579998970031738), UNDEF(0x0), FLOAT(274.198974609375), UNDEF(0x0), FLOAT(-119.44497680664062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(200.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_2_09', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(17), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(18), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(19), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(20), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(21), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(22), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(23), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(24), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(17), UNDEF(0x0), 'Game_Point3', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), 'Game_Point4', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), 'Game_Point5', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), 'Game_Point6', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), 'Game_Point7', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), 'Game_Point8', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), 'Game_Point9', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(24), UNDEF(0x0), 'Game_Point10', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41402), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41177), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.33299994468688965), UNDEF(0x0), FLOAT(0.03299999237060547), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(42018), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(25), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(26), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(27), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(28), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(29), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(30), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(31), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(16), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(25), UNDEF(0x0), 'Game_Point3', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(26), UNDEF(0x0), 'Game_Point4', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(27), UNDEF(0x0), 'Game_Point5', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(28), UNDEF(0x0), 'Game_Point6', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(29), UNDEF(0x0), 'Game_Point7', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(30), UNDEF(0x0), 'Game_Point8', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(31), UNDEF(0x0), 'Game_Point9', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), 'Game_Point10', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(31), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.7749998569488525), UNDEF(0x0), FLOAT(5.994998931884766), UNDEF(0x0), FLOAT(184.6669921875), UNDEF(0x0), FLOAT(147.3599853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.7639999389648438), UNDEF(0x0), FLOAT(5.994998931884766), UNDEF(0x0), FLOAT(184.6839599609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3055), UNDEF(0x0), INT(554), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3054), UNDEF(0x0), INT(553), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(553), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(80), UNDEF(0x0), INT(80), UNDEF(0x0), INT(80), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(553), UNDEF(0x0), FLOAT(0.8499999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(550), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3075), UNDEF(0x0), INT(574), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), FLOAT(2.158999443054199), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(181.40496826171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), FLOAT(-1.9730000495910645), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(181.75897216796875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-3.7159996032714844), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(180.19696044921875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), FLOAT(2.0839996337890625), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(175.04400634765625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), FLOAT(-1.4579997062683105), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(180.2349853515625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), FLOAT(1.8220000267028809), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(158.49298095703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), FLOAT(2.119999885559082), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(151.61700439453125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), FLOAT(-13.489997863769531), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(197.78399658203125), UNDEF(0x0), FLOAT(319.43994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), FLOAT(0.8829998970031738), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.657958984375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), FLOAT(2.6489992141723633), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.5159912109375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), FLOAT(-0.7209999561309814), UNDEF(0x0), FLOAT(6.123998641967773), UNDEF(0x0), FLOAT(179.07696533203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), FLOAT(0.23100000619888306), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(172.656005859375), UNDEF(0x0), FLOAT(125.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), FLOAT(3.165999412536621), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(175.04400634765625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), FLOAT(-2.2129993438720703), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(176.4599609375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), FLOAT(1.1619997024536133), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(178.23699951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), FLOAT(-0.8829998970031738), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(174.802001953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), FLOAT(2.0989999771118164), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(185.6619873046875), UNDEF(0x0), FLOAT(2.1009998321533203), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), FLOAT(-1.5639996528625488), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(177.70196533203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), FLOAT(0.0019999993965029716), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(177.7259521484375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), FLOAT(-3.5809993743896484), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.4219970703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), FLOAT(3.7829999923706055), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(168.41400146484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), FLOAT(2.3919992446899414), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(172.7099609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), FLOAT(-2.421999931335449), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(167.63800048828125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15001), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15003), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15004), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15005), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15006), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo3Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15007), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKatatedakiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15008), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15009), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15010), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15011), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15012), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15014), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15015), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15016), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15017), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15018), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo3Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15019), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKatatedakiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15020), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15021), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15022), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15023), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15020), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01190', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15015), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01185', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), FLOAT(1.5759997367858887), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(171.906005859375), UNDEF(0x0), FLOAT(303.9229736328125), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15022), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01190', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(5.996999740600586), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_2_10', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_2_10', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01191', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(42012), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(550), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(26), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(27), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(28), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(29), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(30), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(31), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_2_07', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_2_08', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_2_10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3055), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(9068), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5502', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c15', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002_c15', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003_c15', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'ef_obj_b026', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chrx010', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), 'event/ev3my04_14_08_08', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), 'battle/scrl07', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), 'battle/scrl10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), 'battle/scrl09', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3074), UNDEF(0x0), 'battle/scrl02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_2_07', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_2_08', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_2_10', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), 'chr0500', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), 'chr0501b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'chr0502', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), 'chr0503a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), 'chr0503b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), 'chr0510', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), 'chr0513_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), 'chr0520_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), 'chr0532a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), 'chr0610', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), 'chr0705', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), 'chr0715', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), 'chr5409', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), 'chr5502', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), 'chr5503', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), 'chr5513_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), 'chr5513a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), 'chr5541b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), 'chr5570b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), 'chr5601', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), 'chr5670b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), 'chr5675a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), 'chr5705a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), 'chr5735_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_2_07', UNDEF(0x0), 'ev_04_14_08_2_07', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_2_08', UNDEF(0x0), 'ev_04_14_08_2_08', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_2_09', UNDEF(0x0), 'ev_04_14_08_2_09', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_2_10', UNDEF(0x0), 'ev_04_14_08_2_10', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'vis3_5009', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'vis3_5010', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'vis3_5011', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), 'vis3_5012', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3051), UNDEF(0x0), 'event/ev3my04_14_08_10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3052), UNDEF(0x0), 'event/ev3my04_14_08_11', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), 'event/ev3my04_14_08_12', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3054), UNDEF(0x0), 'event/ev3my04_14_08_13', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3055), UNDEF(0x0), 'event/ev3my04_14_08_14', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3065), UNDEF(0x0), 'event/ev3my04_14_08_24', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3075), UNDEF(0x0), 'battle/scrl01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(1020), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), 'vis3_5112', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), 'vis3_5113', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0), 'vis3_5114', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), 'vis3_5115', UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), FLOAT(-3.119999885559082), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), FLOAT(-1.9730000495910645), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(181.75897216796875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-3.7159996032714844), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(180.19696044921875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), FLOAT(-1.934000015258789), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(180.135986328125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), FLOAT(-1.4579997062683105), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(180.2349853515625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), FLOAT(1.360999584197998), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(158.49298095703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), FLOAT(2.119999885559082), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(151.61700439453125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), FLOAT(-13.489997863769531), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(197.78399658203125), UNDEF(0x0), FLOAT(319.43798828125), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), FLOAT(-1.61899995803833), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.657958984375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), FLOAT(-0.8190000057220459), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.5159912109375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), FLOAT(-2.106999397277832), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.07696533203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), FLOAT(0.23100000619888306), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(156.95794677734375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), FLOAT(0.340999960899353), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(175.04400634765625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), FLOAT(-2.2129993438720703), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(176.4599609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), FLOAT(-2.0920000076293945), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(178.23699951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), FLOAT(-0.8829998970031738), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(174.802001953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), FLOAT(2.0989999771118164), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(165.6619873046875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), FLOAT(-1.5639996528625488), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(177.70196533203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), FLOAT(0.0019999993965029716), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(177.7259521484375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), FLOAT(-3.5809993743896484), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.4219970703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), FLOAT(-0.44499993324279785), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(168.41400146484375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), FLOAT(-0.24299997091293335), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(172.7099609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), FLOAT(-1.0239996910095215), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(167.63800048828125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(193.64398193359375), UNDEF(0x0), FLOAT(-120.26199340820312), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'Game_Point1', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42018), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42012), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3074), UNDEF(0x0), INT(573), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(150), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(61), UNDEF(0x0), INT(111), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_2_07', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachPhone', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_2_07', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), FLOAT(-0.48399996757507324), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(182.59100341796875), UNDEF(0x0), FLOAT(319.4339599609375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15007), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01185', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(40455), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(56), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), INT(4), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(70), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3065), UNDEF(0x0), INT(564), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(564), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(-0.023999996483325958), UNDEF(0x0), FLOAT(1.4470000267028809), UNDEF(0x0), FLOAT(0.43199992179870605), UNDEF(0x0), FLOAT(371.77392578125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41411), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(89), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(564), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3065), UNDEF(0x0), INT(564), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(564), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(-0.20999997854232788), UNDEF(0x0), FLOAT(1.2779998779296875), UNDEF(0x0), FLOAT(0.2659999132156372), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3051), UNDEF(0x0), INT(550), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(550), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(100), UNDEF(0x0), FLOAT(-42.33399963378906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), INT(571), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), FLOAT(0.23100000619888306), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(156.95794677734375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), FLOAT(2.0989999771118164), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(165.6619873046875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15011), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01190', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15016), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01191', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15019), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15009), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_2_08', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_2_08', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3052), UNDEF(0x0), INT(551), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(-0.7579998970031738), UNDEF(0x0), FLOAT(274.198974609375), UNDEF(0x0), FLOAT(-119.44497680664062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(30), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41044), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41121), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(-0.7579998970031738), UNDEF(0x0), FLOAT(274.198974609375), UNDEF(0x0), FLOAT(-119.44497680664062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(200.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_2_09', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(17), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(18), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(19), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(20), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(21), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(22), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(23), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(24), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(17), UNDEF(0x0), 'Game_Point3', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), 'Game_Point4', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), 'Game_Point5', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), 'Game_Point6', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), 'Game_Point7', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), 'Game_Point8', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), 'Game_Point9', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(24), UNDEF(0x0), 'Game_Point10', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41402), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41177), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.33299994468688965), UNDEF(0x0), FLOAT(0.03299999237060547), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(42018), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(25), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(26), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(27), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(28), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(29), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(30), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(31), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(16), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(25), UNDEF(0x0), 'Game_Point3', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(26), UNDEF(0x0), 'Game_Point4', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(27), UNDEF(0x0), 'Game_Point5', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(28), UNDEF(0x0), 'Game_Point6', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(29), UNDEF(0x0), 'Game_Point7', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(30), UNDEF(0x0), 'Game_Point8', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(31), UNDEF(0x0), 'Game_Point9', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), 'Game_Point10', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(31), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.7749998569488525), UNDEF(0x0), FLOAT(5.994998931884766), UNDEF(0x0), FLOAT(184.6669921875), UNDEF(0x0), FLOAT(147.3599853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.7639999389648438), UNDEF(0x0), FLOAT(5.994998931884766), UNDEF(0x0), FLOAT(184.6839599609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3055), UNDEF(0x0), INT(554), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3054), UNDEF(0x0), INT(553), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(553), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(80), UNDEF(0x0), INT(80), UNDEF(0x0), INT(80), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(553), UNDEF(0x0), FLOAT(0.8499999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(550), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3075), UNDEF(0x0), INT(574), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), FLOAT(2.158999443054199), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(181.40496826171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), FLOAT(-1.9730000495910645), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(181.75897216796875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-3.7159996032714844), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(180.19696044921875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), FLOAT(2.0839996337890625), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(175.04400634765625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), FLOAT(-1.4579997062683105), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(180.2349853515625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), FLOAT(1.8220000267028809), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(158.49298095703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), FLOAT(2.119999885559082), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(151.61700439453125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), FLOAT(-13.489997863769531), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(197.78399658203125), UNDEF(0x0), FLOAT(319.43994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), FLOAT(0.8829998970031738), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.657958984375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), FLOAT(2.6489992141723633), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.5159912109375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), FLOAT(-0.7209999561309814), UNDEF(0x0), FLOAT(6.123998641967773), UNDEF(0x0), FLOAT(179.07696533203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), FLOAT(0.23100000619888306), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(172.656005859375), UNDEF(0x0), FLOAT(125.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), FLOAT(3.165999412536621), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(175.04400634765625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), FLOAT(-2.2129993438720703), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(176.4599609375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), FLOAT(1.1619997024536133), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(178.23699951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), FLOAT(-0.8829998970031738), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(174.802001953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), FLOAT(2.0989999771118164), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(185.6619873046875), UNDEF(0x0), FLOAT(2.1009998321533203), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), FLOAT(-1.5639996528625488), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(177.70196533203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), FLOAT(0.0019999993965029716), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(177.7259521484375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), FLOAT(-3.5809993743896484), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(179.4219970703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), FLOAT(3.7829999923706055), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(168.41400146484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), FLOAT(2.3919992446899414), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(172.7099609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), FLOAT(-2.421999931335449), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(167.63800048828125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15001), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15003), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15004), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15005), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15006), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo3Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15007), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKatatedakiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15008), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15009), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15010), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15011), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15012), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15014), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15015), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15016), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15017), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15018), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo3Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15019), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKatatedakiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15020), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15021), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15022), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15023), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15020), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01190', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15015), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01185', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), FLOAT(1.5759997367858887), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(171.906005859375), UNDEF(0x0), FLOAT(303.9229736328125), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15022), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01190', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(5.996999740600586), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_2_10', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_2_10', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01191', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(42012), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(550), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(26), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(27), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(28), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(29), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(30), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(31), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_2_07', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_2_08', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_2_10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3055), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions MayaEvent04_14_08_2

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(40301))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("chr_set_flag", [INT(40611), INT(1)])
    JumpWhenFalse("Loc_17", LoadVar("PARAM_1"))
    CallFunction("EVENT_BEGIN", [INT(9068)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_5", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr5502', '', INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_3"), 'chr0000_c15', '', INT(0)])
    CallFunction("chr_create", [INT(3), 'chr0002_c15', '', INT(0)])
    CallFunction("chr_create", [INT(2), 'chr5003_c15', '', INT(0)])
    CallFunction("chr_create", [INT(40602), 'ef_obj_b026', '', INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_4"), 'chrx010', '', INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_2"), INT(0), INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_3"), INT(0), INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3049), 'event/ev3my04_14_08_08', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3071), 'battle/scrl07', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3072), 'battle/scrl10', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3073), 'battle/scrl09', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3074), 'battle/scrl02', INT(1)])
    CallFunction("fade_in", [INT(0), INT(0), FLOAT(0.0), INT(0)])

    Label("Loc_17")

    JumpWhenFalse("Loc_18", LoadVar("PARAM_0"))
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_04_14_08_2_07'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_04_14_08_2_08'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv_04_14_08_2_10'])
    CallFunction("chr_create", [INT(15000), 'chr0500', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15001), 'chr0501b', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15002), 'chr0502', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15003), 'chr0503a', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15004), 'chr0503b', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15005), 'chr0510', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15006), 'chr0513_c01', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15007), 'chr0520_c01', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15008), 'chr0532a', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15009), 'chr0610', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15010), 'chr0705', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15011), 'chr0715', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15012), 'chr5409', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15013), 'chr5502', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15014), 'chr5503', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15015), 'chr5513_c01', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15016), 'chr5513a', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15017), 'chr5541b', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15018), 'chr5570b', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15019), 'chr5601', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15020), 'chr5670b', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15021), 'chr5675a', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15022), 'chr5705a', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15023), 'chr5735_c01', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_2_07', 'ev_04_14_08_2_07', INT(2)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_2_08', 'ev_04_14_08_2_08', INT(2)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_2_09', 'ev_04_14_08_2_09', INT(2)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_2_10', 'ev_04_14_08_2_10', INT(2)])
    CallFunction("portrait_create", [INT(9), 'vis3_5009', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(10), 'vis3_5010', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(11), 'vis3_5011', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(12), 'vis3_5012', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3051), 'event/ev3my04_14_08_10', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3052), 'event/ev3my04_14_08_11', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3053), 'event/ev3my04_14_08_12', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3054), 'event/ev3my04_14_08_13', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3055), 'event/ev3my04_14_08_14', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3065), 'event/ev3my04_14_08_24', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3075), 'battle/scrl01', INT(1)])
    CallFunction("end_async", [])

    Label("Loc_18")

    JumpWhenFalse("Loc_19", or2(equal(LoadVar("PARAM_1"), INT(0)), equal(LoadVar("PARAM_0"), INT(1))))
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_19")

    JumpWhenFalse("Loc_20", LoadVar("PARAM_1"))
    CallFunction("SOUND_PLAY_BGM", [INT(1020), INT(2), INT(0), FLOAT(0.0), add(INT(370000), multiply(FLOAT(63.66749572753906), INT(48000))), INT(0), INT(244)])
    CallFunction("start_timer", [])

    Label("Loc_20")

    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(2)])
    CallFunction("portrait_create", [INT(23), 'vis3_5112', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(24), 'vis3_5113', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(25), 'vis3_5114', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(26), 'vis3_5115', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_show", [INT(23)])
    CallFunction("map_change_env", [INT(0)])
    CallFunction("chr_face", [LoadVar("VAR_2"), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    CallFunction("chr_face", [LoadVar("VAR_3"), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    CallFunction("chr_set_shadow_dir", [FLOAT(0.5), INT(-1), INT(-1)])
    CallFunction("chr_reset_light_rot", [INT(-1)])
    CallFunction("chr_set_flag", [LoadVar("VAR_2"), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [LoadVar("VAR_3"), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(3), or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_set_flag", [INT(2), or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_set_flag", [LoadVar("VAR_4"), or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_set_flag", [INT(40602), or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_set_pos", [INT(15000), FLOAT(-3.119999885559082), FLOAT(5.996999740600586), FLOAT(179.125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15001), FLOAT(-1.9730000495910645), FLOAT(5.996999740600586), FLOAT(181.75897216796875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15002), FLOAT(-3.7159996032714844), FLOAT(5.996999740600586), FLOAT(180.19696044921875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15003), FLOAT(-1.934000015258789), FLOAT(5.996999740600586), FLOAT(180.135986328125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15004), FLOAT(-1.4579997062683105), FLOAT(5.996999740600586), FLOAT(180.2349853515625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15005), FLOAT(1.360999584197998), FLOAT(5.996999740600586), FLOAT(158.49298095703125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15006), FLOAT(2.119999885559082), FLOAT(5.996999740600586), FLOAT(151.61700439453125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15007), FLOAT(-13.489997863769531), FLOAT(5.996999740600586), FLOAT(197.78399658203125), FLOAT(319.43798828125)])
    CallFunction("chr_set_pos", [INT(15008), FLOAT(-1.61899995803833), FLOAT(5.996999740600586), FLOAT(179.657958984375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15009), FLOAT(-0.8190000057220459), FLOAT(5.996999740600586), FLOAT(179.5159912109375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15010), FLOAT(-2.106999397277832), FLOAT(5.996999740600586), FLOAT(179.07696533203125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15011), FLOAT(0.23100000619888306), FLOAT(5.996999740600586), FLOAT(156.95794677734375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(15012), FLOAT(0.340999960899353), FLOAT(5.996999740600586), FLOAT(175.04400634765625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15013), FLOAT(-2.2129993438720703), FLOAT(5.996999740600586), FLOAT(176.4599609375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15014), FLOAT(-2.0920000076293945), FLOAT(5.996999740600586), FLOAT(178.23699951171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15015), FLOAT(-0.8829998970031738), FLOAT(5.996999740600586), FLOAT(174.802001953125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15016), FLOAT(2.0989999771118164), FLOAT(5.996999740600586), FLOAT(165.6619873046875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(15017), FLOAT(-1.5639996528625488), FLOAT(5.996999740600586), FLOAT(177.70196533203125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15018), FLOAT(0.0019999993965029716), FLOAT(5.996999740600586), FLOAT(177.7259521484375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15019), FLOAT(-3.5809993743896484), FLOAT(5.996999740600586), FLOAT(179.4219970703125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15020), FLOAT(-0.44499993324279785), FLOAT(5.996999740600586), FLOAT(168.41400146484375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15021), FLOAT(-0.24299997091293335), FLOAT(5.996999740600586), FLOAT(172.7099609375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15022), FLOAT(-1.0239996910095215), FLOAT(5.996999740600586), FLOAT(167.63800048828125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15023), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_alpha", [INT(40602), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(40602), FLOAT(1.1999998092651367), FLOAT(0.7999999523162842), FLOAT(0.5999999046325684), INT(0), INT(3), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_4"), FLOAT(0.0), FLOAT(193.64398193359375), FLOAT(-120.26199340820312), INT(0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [FLOAT(1.0), FLOAT(20.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_blur_level", [INT(3), FLOAT(0.0), INT(3)])
    CallFunction("event_maya_scene_attach_camera", ['gameCamera', INT(2), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_2"), 'Game_Point', INT(2)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_3"), 'Game_Point0', INT(2)])
    CallFunction("event_maya_scene_attach_chr", [INT(40602), 'Game_Point1', INT(2)])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(0), INT(0), INT(2)])
    CallFunction("get_timer", [])
    AssignVar("VAR_5", LoadResult(0))
    AssignVar("VAR_6", 'カット07_サイフォンが消える ')
    POP2(2)
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(42018), FLOAT(-8.0), INT(1), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42012), FLOAT(-10.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), INT(0), INT(2)])
    CallFunction("MayaEvent04_14_08_2ChrDisp", [LoadVar("VAR_2"), LoadVar("VAR_3"), INT(1), INT(0)])
    CallFunction("chr_reset_flag", [INT(15000), INT(2)])
    CallFunction("chr_reset_flag", [INT(15001), INT(2)])
    CallFunction("chr_reset_flag", [INT(15002), INT(2)])
    CallFunction("chr_reset_flag", [INT(15003), INT(2)])
    CallFunction("chr_reset_flag", [INT(15004), INT(2)])
    CallFunction("chr_reset_flag", [INT(15005), INT(2)])
    CallFunction("chr_reset_flag", [INT(15006), INT(2)])
    CallFunction("chr_reset_flag", [INT(15007), INT(2)])
    CallFunction("chr_reset_flag", [INT(15008), INT(2)])
    CallFunction("chr_reset_flag", [INT(15009), INT(2)])
    CallFunction("chr_reset_flag", [INT(15010), INT(2)])
    CallFunction("chr_reset_flag", [INT(15011), INT(2)])
    CallFunction("chr_reset_flag", [INT(15012), INT(2)])
    CallFunction("chr_reset_flag", [INT(15013), INT(2)])
    CallFunction("chr_reset_flag", [INT(15014), INT(2)])
    CallFunction("chr_reset_flag", [INT(15015), INT(2)])
    CallFunction("chr_reset_flag", [INT(15016), INT(2)])
    CallFunction("chr_reset_flag", [INT(15017), INT(2)])
    CallFunction("chr_reset_flag", [INT(15018), INT(2)])
    CallFunction("chr_reset_flag", [INT(15019), INT(2)])
    CallFunction("chr_reset_flag", [INT(15020), INT(2)])
    CallFunction("chr_reset_flag", [INT(15021), INT(2)])
    CallFunction("chr_reset_flag", [INT(15022), INT(2)])
    CallFunction("chr_reset_flag", [INT(15023), INT(2)])
    CallFunction("chr_look_chr", [INT(15000), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15001), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15002), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15003), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15004), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15005), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15006), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15007), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15008), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15009), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15010), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15011), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15012), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15013), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15014), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15015), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15016), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15017), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15018), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15019), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15020), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15021), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15022), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(15023), LoadVar("VAR_4"), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3074), INT(573), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(573), FLOAT(0.5), FLOAT(0.5), INT(0), INT(0), INT(0), INT(150), INT(2), INT(2), INT(2)])
    CallFunction("effect_set_color", [INT(65535), INT(573), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_light_rot", [INT(61), INT(111), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_2_07', INT(2)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniAttachPhone', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv_04_14_08_2_07', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_2"), INT(1), INT(1)])
    CallFunction("chr_set_pos", [INT(15007), FLOAT(-0.48399996757507324), FLOAT(5.996999740600586), FLOAT(182.59100341796875), FLOAT(319.4339599609375)])
    Command("SetAnimation", [INT(15007), INT(2), 'AniEv01185', INT(0)])
    CallFunction("chr_move_forward", [INT(15007), FLOAT(20.0), FLOAT(4.0), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(20), INT(0)])
    CallFunction("portrait_show", [INT(9)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(40), INT(0)])
    CallFunction("sound_play_voice", [INT(65535), INT(40455), FLOAT(-7.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(56), INT(0)])
    CallFunction("chr_attach_set_color", [LoadVar("VAR_2"), INT(2), INT(4), INT(1), INT(1), INT(1), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(70), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3065), INT(564), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(564), LoadVar("VAR_2"), FLOAT(-0.023999996483325958), FLOAT(1.4470000267028809), FLOAT(0.43199992179870605), FLOAT(371.77392578125), FLOAT(0.0), FLOAT(0.0), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552), '', INT(3)])
    CallFunction("sound_play_se", [INT(41411), FLOAT(-4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-3.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(89), INT(0)])
    CallFunction("chr_attach_set_alpha", [LoadVar("VAR_2"), INT(2), FLOAT(0.0), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("wait_timer", [subtract(FLOAT(68.21725463867188), multiply(LoadVar("PARAM_1"), FLOAT(63.66749572753906)))])
    CallFunction("chr_reset_light_rot", [INT(-1)])
    CallFunction("effect_stop", [INT(65535), INT(564), INT(0), FLOAT(0.0)])
    CallFunction("portrait_hide", [INT(9)])
    CallFunction("get_timer", [])
    AssignVar("VAR_5", LoadResult(0))
    AssignVar("VAR_6", 'カット08_立ち上る瓦礫 ')
    POP2(2)
    CallFunction("MayaEvent04_14_08_2ChrDisp", [LoadVar("VAR_2"), LoadVar("VAR_3"), INT(1), INT(0)])
    CallFunction("chr_reset_flag", [INT(40602), INT(2)])
    CallFunction("effect_play", [INT(65535), INT(3065), INT(564), INT(128), FLOAT(0.5), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(564), LoadVar("VAR_2"), FLOAT(-0.20999997854232788), FLOAT(1.2779998779296875), FLOAT(0.2659999132156372), INT(0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552), '', INT(3)])
    CallFunction("effect_play", [INT(65535), INT(3051), INT(550), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(550), FLOAT(0.0), INT(100), FLOAT(-42.33399963378906), INT(0), INT(0), INT(0), INT(100), INT(100), INT(100)])
    CallFunction("effect_set_transform", [INT(65535), INT(573), INT(0), FLOAT(0.75), INT(0), INT(0), INT(0), INT(180), INT(1), INT(1), INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3072), INT(571), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(571), FLOAT(0.0), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(571), FLOAT(0.3999999761581421), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [INT(15011), FLOAT(0.23100000619888306), FLOAT(5.996999740600586), FLOAT(156.95794677734375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(15016), FLOAT(2.0989999771118164), FLOAT(5.996999740600586), FLOAT(165.6619873046875), FLOAT(0.0)])
    Command("SetAnimation", [INT(15011), INT(2), 'AniEv01190', INT(0)])
    Command("SetAnimation", [INT(15016), INT(2), 'AniEv01191', INT(0)])
    CallFunction("chr_move_forward", [INT(15011), FLOAT(20.0), FLOAT(4.0), INT(0), INT(0)])
    CallFunction("chr_move_forward", [INT(15016), FLOAT(20.0), FLOAT(4.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(15019), INT(2), 'AniEvTemune', INT(0)])
    Command("SetAnimation", [INT(15009), INT(2), 'AniEvHirumiLoop', INT(0)])
    Command("SetAnimation", [INT(15002), INT(2), 'AniEvOdorokiLoop', INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_2_08', INT(2)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv_04_14_08_2_08', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_2"), INT(1), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(2), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3052), INT(551), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(551), FLOAT(-0.7579998970031738), FLOAT(274.198974609375), FLOAT(-119.44497680664062), INT(0), INT(0), INT(0), INT(30), INT(30), INT(30)])
    CallFunction("effect_set_alpha", [INT(65535), INT(551), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(551), FLOAT(1.0), FLOAT(0.5), INT(0)])
    CallFunction("sound_play_se", [INT(41044), FLOAT(-14.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41121), FLOAT(-6.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(5), INT(0)])
    CallFunction("portrait_hide", [INT(23)])
    CallFunction("portrait_show", [INT(24)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(10), INT(0)])
    CallFunction("portrait_show", [INT(10)])
    CallFunction("wait_timer", [subtract(FLOAT(71.2178955078125), multiply(LoadVar("PARAM_1"), FLOAT(63.66749572753906)))])
    CallFunction("portrait_hide", [INT(10)])
    CallFunction("get_timer", [])
    AssignVar("VAR_5", LoadResult(0))
    AssignVar("VAR_6", 'カット09_7つの光が旋回 ')
    POP2(2)
    CallFunction("MayaEvent04_14_08_2ChrDisp", [LoadVar("VAR_2"), LoadVar("VAR_3"), INT(0), INT(0)])
    CallFunction("chr_reset_flag", [INT(40602), INT(2)])
    CallFunction("effect_set_transform", [INT(65535), INT(551), FLOAT(-0.7579998970031738), FLOAT(274.198974609375), FLOAT(-119.44497680664062), INT(0), INT(0), INT(0), INT(25), INT(25), INT(25)])
    CallFunction("screen_dof_set_enable", [INT(1)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(0.5), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_chr", [LoadVar("VAR_4"), '', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [FLOAT(200.0), FLOAT(300.0), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_flag", [INT(15000), INT(2)])
    CallFunction("chr_set_flag", [INT(15001), INT(2)])
    CallFunction("chr_set_flag", [INT(15002), INT(2)])
    CallFunction("chr_set_flag", [INT(15003), INT(2)])
    CallFunction("chr_set_flag", [INT(15004), INT(2)])
    CallFunction("chr_set_flag", [INT(15005), INT(2)])
    CallFunction("chr_set_flag", [INT(15006), INT(2)])
    CallFunction("chr_set_flag", [INT(15007), INT(2)])
    CallFunction("chr_set_flag", [INT(15008), INT(2)])
    CallFunction("chr_set_flag", [INT(15009), INT(2)])
    CallFunction("chr_set_flag", [INT(15010), INT(2)])
    CallFunction("chr_set_flag", [INT(15011), INT(2)])
    CallFunction("chr_set_flag", [INT(15012), INT(2)])
    CallFunction("chr_set_flag", [INT(15013), INT(2)])
    CallFunction("chr_set_flag", [INT(15014), INT(2)])
    CallFunction("chr_set_flag", [INT(15015), INT(2)])
    CallFunction("chr_set_flag", [INT(15016), INT(2)])
    CallFunction("chr_set_flag", [INT(15017), INT(2)])
    CallFunction("chr_set_flag", [INT(15018), INT(2)])
    CallFunction("chr_set_flag", [INT(15019), INT(2)])
    CallFunction("chr_set_flag", [INT(15020), INT(2)])
    CallFunction("chr_set_flag", [INT(15021), INT(2)])
    CallFunction("chr_set_flag", [INT(15022), INT(2)])
    CallFunction("chr_set_flag", [INT(15023), INT(2)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_2_09', INT(2)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniWait', INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(17), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(18), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(19), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(20), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(21), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(22), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(23), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(24), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(17), 'Game_Point3', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(18), 'Game_Point4', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(19), 'Game_Point5', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(20), 'Game_Point6', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(21), 'Game_Point7', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(22), 'Game_Point8', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(23), 'Game_Point9', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(24), 'Game_Point10', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_set_hsv", [INT(65535), INT(18), multiply(FLOAT(0.125), INT(1)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(19), multiply(FLOAT(0.125), INT(2)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(20), multiply(FLOAT(0.125), INT(3)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(21), multiply(FLOAT(0.125), INT(4)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(22), multiply(FLOAT(0.125), INT(5)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(23), multiply(FLOAT(0.125), INT(6)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(24), multiply(FLOAT(0.125), INT(7)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41402), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41177), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(10), INT(0)])
    CallFunction("portrait_show", [INT(11)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(40), INT(0)])
    CallFunction("portrait_hide", [INT(24)])
    CallFunction("portrait_show", [INT(25)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), subtract(INT(105), INT(10)), INT(0)])
    CallFunction("fade_out", [divide(INT(10), FLOAT(30.0)), INT(1), FLOAT(1.0), INT(2)])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(500), FLOAT(1.0), FLOAT(100.0), FLOAT(0.19999998807907104), FLOAT(0.33299994468688965), FLOAT(0.03299999237060547), FLOAT(0.19999998807907104), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("sound_stop_se", [INT(42018), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41125), FLOAT(6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(2)])
    CallFunction("map_change_env", [INT(7)])
    CallFunction("portrait_hide", [INT(11)])
    CallFunction("wait_timer", [subtract(FLOAT(75.26876831054688), multiply(LoadVar("PARAM_1"), FLOAT(63.66749572753906)))])
    CallFunction("effect_stop", [INT(65535), INT(571), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(573), INT(0), FLOAT(0.0)])
    CallFunction("get_timer", [])
    AssignVar("VAR_5", LoadResult(0))
    AssignVar("VAR_6", 'カット10_7つの魔法陣が展開 ')
    POP2(2)
    CallFunction("MayaEvent04_14_08_2ChrDisp", [LoadVar("VAR_2"), LoadVar("VAR_3"), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(40602), INT(2)])
    CallFunction("effect_set_alpha", [INT(65535), INT(551), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(25), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(26), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(27), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(28), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(29), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(30), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(31), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(16), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(25), 'Game_Point3', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(26), 'Game_Point4', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(27), 'Game_Point5', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(28), 'Game_Point6', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(29), 'Game_Point7', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(30), 'Game_Point8', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(31), 'Game_Point9', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(16), 'Game_Point10', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(2)])
    CallFunction("effect_set_hsv", [INT(65535), INT(31), multiply(FLOAT(0.125), INT(1)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(16), multiply(FLOAT(0.125), INT(2)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(26), multiply(FLOAT(0.125), INT(3)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(27), multiply(FLOAT(0.125), INT(4)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(28), multiply(FLOAT(0.125), INT(5)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(29), multiply(FLOAT(0.125), INT(6)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(30), multiply(FLOAT(0.125), INT(7)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41282), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [divide(INT(30), FLOAT(30.0)), INT(1), INT(0), INT(2)])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(500), FLOAT(1.0), FLOAT(100.0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(1), INT(1), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_reset_flag", [INT(3), INT(2)])
    CallFunction("chr_reset_flag", [INT(2), INT(2)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-0.7749998569488525), FLOAT(5.994998931884766), FLOAT(184.6669921875), FLOAT(147.3599853515625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(0.7639999389648438), FLOAT(5.994998931884766), FLOAT(184.6839599609375), FLOAT(180.0)])
    CallFunction("chr_look_chr", [INT(3), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_look_chr", [INT(2), LoadVar("VAR_4"), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3055), INT(554), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(554), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(10), INT(10), INT(10)])
    CallFunction("effect_set_speed", [INT(65535), INT(554), FLOAT(0.25), INT(0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(554), INT(0), FLOAT(0.6999998092651367), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3054), INT(553), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(553), LoadVar("VAR_4"), INT(0), INT(100), INT(0), INT(0), INT(0), INT(0), INT(80), INT(80), INT(80), '', INT(3)])
    CallFunction("effect_set_speed", [INT(65535), INT(553), FLOAT(0.8499999046325684), INT(0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(550), FLOAT(0.19999998807907104), FLOAT(0.5), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3075), INT(574), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(574), INT(0), FLOAT(0.19999998807907104), INT(0), INT(0), INT(0), INT(0), INT(20), INT(1), INT(1)])
    CallFunction("effect_set_color", [INT(65535), INT(574), divide(INT(74), FLOAT(256.0)), divide(INT(72), FLOAT(256.0)), divide(INT(22), FLOAT(256.0)), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(574), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_reset_flag", [INT(15000), INT(2)])
    CallFunction("chr_reset_flag", [INT(15001), INT(2)])
    CallFunction("chr_reset_flag", [INT(15002), INT(2)])
    CallFunction("chr_reset_flag", [INT(15003), INT(2)])
    CallFunction("chr_reset_flag", [INT(15004), INT(2)])
    CallFunction("chr_reset_flag", [INT(15005), INT(2)])
    CallFunction("chr_reset_flag", [INT(15006), INT(2)])
    CallFunction("chr_reset_flag", [INT(15007), INT(2)])
    CallFunction("chr_reset_flag", [INT(15008), INT(2)])
    CallFunction("chr_reset_flag", [INT(15009), INT(2)])
    CallFunction("chr_reset_flag", [INT(15010), INT(2)])
    CallFunction("chr_reset_flag", [INT(15011), INT(2)])
    CallFunction("chr_reset_flag", [INT(15012), INT(2)])
    CallFunction("chr_reset_flag", [INT(15013), INT(2)])
    CallFunction("chr_reset_flag", [INT(15014), INT(2)])
    CallFunction("chr_reset_flag", [INT(15015), INT(2)])
    CallFunction("chr_reset_flag", [INT(15016), INT(2)])
    CallFunction("chr_reset_flag", [INT(15017), INT(2)])
    CallFunction("chr_reset_flag", [INT(15018), INT(2)])
    CallFunction("chr_reset_flag", [INT(15019), INT(2)])
    CallFunction("chr_reset_flag", [INT(15020), INT(2)])
    CallFunction("chr_reset_flag", [INT(15021), INT(2)])
    CallFunction("chr_reset_flag", [INT(15022), INT(2)])
    CallFunction("chr_reset_flag", [INT(15023), INT(2)])
    CallFunction("chr_set_pos", [INT(15000), FLOAT(2.158999443054199), FLOAT(5.996999740600586), FLOAT(181.40496826171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15001), FLOAT(-1.9730000495910645), FLOAT(5.996999740600586), FLOAT(181.75897216796875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15002), FLOAT(-3.7159996032714844), FLOAT(5.996999740600586), FLOAT(180.19696044921875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15003), FLOAT(2.0839996337890625), FLOAT(5.996999740600586), FLOAT(175.04400634765625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15004), FLOAT(-1.4579997062683105), FLOAT(5.996999740600586), FLOAT(180.2349853515625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15005), FLOAT(1.8220000267028809), FLOAT(5.996999740600586), FLOAT(158.49298095703125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15006), FLOAT(2.119999885559082), FLOAT(5.996999740600586), FLOAT(151.61700439453125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15007), FLOAT(-13.489997863769531), FLOAT(5.996999740600586), FLOAT(197.78399658203125), FLOAT(319.43994140625)])
    CallFunction("chr_set_pos", [INT(15008), FLOAT(0.8829998970031738), FLOAT(5.996999740600586), FLOAT(179.657958984375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15009), FLOAT(2.6489992141723633), FLOAT(5.996999740600586), FLOAT(179.5159912109375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15010), FLOAT(-0.7209999561309814), FLOAT(6.123998641967773), FLOAT(179.07696533203125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15011), FLOAT(0.23100000619888306), FLOAT(5.996999740600586), FLOAT(172.656005859375), FLOAT(125.5)])
    CallFunction("chr_set_pos", [INT(15012), FLOAT(3.165999412536621), FLOAT(5.996999740600586), FLOAT(175.04400634765625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15013), FLOAT(-2.2129993438720703), FLOAT(5.996999740600586), FLOAT(176.4599609375), INT(0)])
    CallFunction("chr_set_pos", [INT(15014), FLOAT(1.1619997024536133), FLOAT(5.996999740600586), FLOAT(178.23699951171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15015), FLOAT(-0.8829998970031738), FLOAT(5.996999740600586), FLOAT(174.802001953125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15016), FLOAT(2.0989999771118164), FLOAT(5.996999740600586), FLOAT(185.6619873046875), FLOAT(2.1009998321533203)])
    CallFunction("chr_set_pos", [INT(15017), FLOAT(-1.5639996528625488), FLOAT(5.996999740600586), FLOAT(177.70196533203125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15018), FLOAT(0.0019999993965029716), FLOAT(5.996999740600586), FLOAT(177.7259521484375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15019), FLOAT(-3.5809993743896484), FLOAT(5.996999740600586), FLOAT(179.4219970703125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15020), FLOAT(3.7829999923706055), FLOAT(5.996999740600586), FLOAT(168.41400146484375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(15021), FLOAT(2.3919992446899414), FLOAT(5.996999740600586), FLOAT(172.7099609375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15022), FLOAT(-2.421999931335449), FLOAT(5.996999740600586), FLOAT(167.63800048828125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(15023), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(15001), INT(2), 'AniEvHirumiLoop', INT(0)])
    Command("SetAnimation", [INT(15002), INT(2), 'AniEvWait2', INT(0)])
    Command("SetAnimation", [INT(15003), INT(2), 'AniEvOdorokiLoop', INT(0)])
    Command("SetAnimation", [INT(15004), INT(2), 'AniEvKintyoLoop', INT(0)])
    Command("SetAnimation", [INT(15005), INT(2), 'AniEvKintyo2Loop', INT(0)])
    Command("SetAnimation", [INT(15006), INT(2), 'AniEvKintyo3Loop', INT(0)])
    Command("SetAnimation", [INT(15007), INT(2), 'AniEvKatatedakiLoop', INT(0)])
    Command("SetAnimation", [INT(15008), INT(2), 'AniEvTemuneLoop', INT(0)])
    Command("SetAnimation", [INT(15009), INT(2), 'AniEvKintyo2Loop', INT(0)])
    Command("SetAnimation", [INT(15010), INT(2), 'AniEvTekosiLoop', INT(0)])
    Command("SetAnimation", [INT(15011), INT(2), 'AniEvUdegumiLoop', INT(0)])
    Command("SetAnimation", [INT(15012), INT(2), 'AniEvUdegumiF', INT(0)])
    Command("SetAnimation", [INT(15013), INT(2), 'AniEvHirumiLoop', INT(0)])
    Command("SetAnimation", [INT(15014), INT(2), 'AniEvWait2', INT(0)])
    Command("SetAnimation", [INT(15015), INT(2), 'AniEvOdorokiLoop', INT(0)])
    Command("SetAnimation", [INT(15016), INT(2), 'AniEvKintyoLoop', INT(0)])
    Command("SetAnimation", [INT(15017), INT(2), 'AniEvKintyo2Loop', INT(0)])
    Command("SetAnimation", [INT(15018), INT(2), 'AniEvKintyo3Loop', INT(0)])
    Command("SetAnimation", [INT(15019), INT(2), 'AniEvKatatedakiLoop', INT(0)])
    Command("SetAnimation", [INT(15020), INT(2), 'AniEvTemuneLoop', INT(0)])
    Command("SetAnimation", [INT(15021), INT(2), 'AniEvSianLoop', INT(0)])
    Command("SetAnimation", [INT(15022), INT(2), 'AniEvTekosiLoop', INT(0)])
    Command("SetAnimation", [INT(15023), INT(2), 'AniEvUdegumiLoop', INT(0)])
    Command("SetAnimation", [INT(15020), INT(2), 'AniEv01190', INT(0)])
    CallFunction("chr_move_forward", [INT(15020), FLOAT(20.0), FLOAT(4.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(15015), INT(2), 'AniEv01185', INT(0)])
    CallFunction("chr_set_pos", [INT(15015), FLOAT(1.5759997367858887), FLOAT(5.996999740600586), FLOAT(171.906005859375), FLOAT(303.9229736328125)])
    CallFunction("chr_move_forward", [INT(15015), FLOAT(20.0), FLOAT(2.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(15022), INT(2), 'AniEv01190', INT(0)])
    CallFunction("chr_set_pos", [INT(15022), subtract(FLOAT(-2.421999931335449), FLOAT(0.5)), FLOAT(5.996999740600586), add(FLOAT(167.63800048828125), INT(5)), FLOAT(0.0)])
    CallFunction("chr_move_forward", [INT(15022), FLOAT(20.0), FLOAT(2.0), INT(0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_2_10', INT(2)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv_04_14_08_2_10', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_3"), INT(1), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_3"), INT(4), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_3"), INT(2)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_3"), INT(30), INT(0)])
    CallFunction("screen_dof_set_focus_chr", [LoadVar("VAR_3"), 'Head', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(15013), INT(2), 'AniEv01191', INT(0)])
    CallFunction("chr_move_forward", [INT(15013), FLOAT(20.0), FLOAT(4.0), INT(0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(574), FLOAT(1.0), FLOAT(2.0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_3"), INT(40), INT(0)])
    CallFunction("portrait_show", [INT(12)])
    CallFunction("chr_wait_animeclip_frame_from_end", [LoadVar("VAR_3"), INT(30), INT(0)])
    CallFunction("fade_out", [INT(1), INT(1), FLOAT(1.0), INT(2)])
    CallFunction("sound_stop_se", [INT(42012), INT(1)])
    CallFunction("wait_timer", [subtract(FLOAT(80.136474609375), multiply(LoadVar("PARAM_1"), FLOAT(63.66749572753906)))])
    CallFunction("portrait_hide", [INT(12)])
    CallFunction("effect_stop", [INT(65535), INT(550), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(551), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(554), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(574), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(17), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(18), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(19), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(20), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(21), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(22), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(23), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(24), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(25), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(26), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(27), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(28), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(29), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(30), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(31), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(16), INT(0), FLOAT(0.0)])
    CallFunction("event_maya_scene_detach_camera", [INT(2), INT(0)])
    CallFunction("event_maya_scene_detach_chr", [INT(0), INT(2)])
    CallFunction("event_maya_scene_detach_chr", [INT(40602), INT(2)])
    CallFunction("event_maya_scene_release", [INT(2)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), or1(or1(INT(8), INT(16)), INT(2))])
    CallFunction("chr_reset_flag", [LoadVar("VAR_3"), or1(or1(INT(8), INT(16)), INT(2))])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_04_14_08_2_07'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_04_14_08_2_08'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv_04_14_08_2_10'])
    CallFunction("chr_face", [LoadVar("VAR_2"), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_face", [LoadVar("VAR_3"), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'DefaultFace', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'DefaultFace', INT(0)])
    CallFunction("screen_dof_set_focus_range", [INT(0), INT(10), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(0)])
    CallFunction("portrait_hide", [INT(25)])
    CallFunction("portrait_release", [INT(9)])
    CallFunction("portrait_release", [INT(10)])
    CallFunction("portrait_release", [INT(11)])
    CallFunction("portrait_release", [INT(12)])
    CallFunction("portrait_release", [INT(23)])
    CallFunction("portrait_release", [INT(24)])
    CallFunction("portrait_release", [INT(25)])
    CallFunction("portrait_release", [INT(26)])
    CallFunction("get_timer", [])
    AssignVar("VAR_5", LoadResult(0))
    AssignVar("VAR_6", 'タイマー終了 ')
    POP2(2)
    JumpWhenFalse("Loc_21", LoadVar("PARAM_1"))
    CallFunction("stop_timer", [])
    CallFunction("effect_release", [INT(65535), INT(3055), INT(0)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(1), INT(0), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    CallFunction("chr_release", [LoadVar("VAR_3")])
    CallFunction("chr_release", [INT(40602)])
    CallFunction("chr_release", [INT(15001)])
    CallFunction("chr_release", [INT(15002)])
    CallFunction("chr_release", [INT(15003)])
    CallFunction("chr_release", [INT(15004)])
    CallFunction("chr_release", [INT(15005)])
    CallFunction("chr_release", [INT(15006)])
    CallFunction("chr_release", [INT(15007)])
    CallFunction("chr_release", [INT(15008)])
    CallFunction("chr_release", [INT(15009)])
    CallFunction("chr_release", [INT(15010)])
    CallFunction("chr_release", [INT(15011)])
    CallFunction("chr_release", [INT(15012)])
    CallFunction("chr_release", [INT(15013)])
    CallFunction("chr_release", [INT(15014)])
    CallFunction("chr_release", [INT(15015)])
    CallFunction("chr_release", [INT(15016)])
    CallFunction("chr_release", [INT(15017)])
    CallFunction("chr_release", [INT(15018)])
    CallFunction("chr_release", [INT(15019)])
    CallFunction("chr_release", [INT(15020)])
    CallFunction("chr_release", [INT(15021)])
    CallFunction("chr_release", [INT(15022)])
    CallFunction("chr_release", [INT(15023)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("SelectScene", [INT(1)])

    Label("Loc_21")

    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x384e2
    set_current_function("MayaEvent04_14_08_2ChrDisp")
    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions MayaEvent04_14_08_2ChrDisp

    JumpWhenFalse("Loc_22", LoadVar("PARAM_1"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_3"), INT(2)])
    JUMP('Loc_23')

    Label("Loc_22")

    CallFunction("chr_set_flag", [LoadVar("PARAM_3"), INT(2)])

    Label("Loc_23")

    JumpWhenFalse("Loc_24", LoadVar("PARAM_0"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_2"), INT(2)])
    JUMP('Loc_25')

    Label("Loc_24")

    CallFunction("chr_set_flag", [LoadVar("PARAM_2"), INT(2)])

    Label("Loc_25")

    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x38573
    set_current_function("MayaEvent04_14_08_3")
    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(9069), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'chr5001_c49', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'chr5001_c49', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chrx010', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), 'event/ev3my04_14_08_12', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3055), UNDEF(0x0), 'event/ev3my04_14_08_14', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3052), UNDEF(0x0), 'event/ev3my04_14_08_11', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), 'event/ev3my04_14_08_06', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), 'battle/scrl07', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), 'battle/scrl10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), 'battle/scrl09', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3074), UNDEF(0x0), 'battle/scrl02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3075), UNDEF(0x0), 'battle/scrl01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_11', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_12', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_13', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_14', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3056), UNDEF(0x0), 'event/ev3my04_14_08_15', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3057), UNDEF(0x0), 'event/ev3my04_14_08_16', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), 'event/ev3my04_14_08_17', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), 'event/ev3my04_14_08_18', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3060), UNDEF(0x0), 'event/ev3my04_14_08_19', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3061), UNDEF(0x0), 'event/ev3my04_14_08_20', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3062), UNDEF(0x0), 'event/ev3my04_14_08_21', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3064), UNDEF(0x0), 'event/ev3my04_14_08_23', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3066), UNDEF(0x0), 'event/ev3my04_14_08_25', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), 'event/ev3my04_14_08_27', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3069), UNDEF(0x0), 'event/ev3my04_14_08_28', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3070), UNDEF(0x0), 'event/ev3my04_14_08_29', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_3_11', UNDEF(0x0), 'ev_04_14_08_3_11', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_3_12', UNDEF(0x0), 'ev_04_14_08_3_12', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_3_13', UNDEF(0x0), 'ev_04_14_08_3_13', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_3_14', UNDEF(0x0), 'ev_04_14_08_3_14', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_3_15', UNDEF(0x0), 'ev_04_14_08_3_15', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), 'vis3_5013', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), 'vis3_5014', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'vis3_5015', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(16), UNDEF(0x0), 'vis3_5016', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), 'vis3_5018', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'vis3_5019', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), 'vis3_5020', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(1020), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), 'vis3_5115', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), 'vis3_5117', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0), 'vis3_5118', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0), 'vis3_5119', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'Game_Point', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(78.25198364257812), UNDEF(0x0), FLOAT(-526.89697265625), UNDEF(0x0), FLOAT(85.24697875976562), UNDEF(0x0), INT(45), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3055), UNDEF(0x0), INT(554), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-526.89697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3070), UNDEF(0x0), INT(569), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(569), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-526.89697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3074), UNDEF(0x0), INT(573), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(160), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42124), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_3_11', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_3_11', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), INT(546), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Center_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3057), UNDEF(0x0), INT(556), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(556), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(556), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(170), UNDEF(0x0), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_3_12', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_3_12', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), FLOAT(0.7699999809265137), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(16), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(17), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(18), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(19), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(20), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(21), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(22), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(23), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), 'Game_Point3', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(17), UNDEF(0x0), 'Game_Point4', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), 'Game_Point5', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), 'Game_Point6', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), 'Game_Point7', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), 'Game_Point8', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), 'Game_Point9', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), 'Game_Point10', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.7999999523162842), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(0), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(1), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(2), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(3), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(4), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(5), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(6), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(7), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), 'Game_Point3', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(1), UNDEF(0x0), 'Game_Point4', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), 'Game_Point5', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3), UNDEF(0x0), 'Game_Point6', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(4), UNDEF(0x0), 'Game_Point7', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(5), UNDEF(0x0), 'Game_Point8', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(6), UNDEF(0x0), 'Game_Point9', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(7), UNDEF(0x0), 'Game_Point10', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41366), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_3_13', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_3_13', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3056), UNDEF(0x0), INT(555), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(555), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41620), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(75), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(99), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3064), UNDEF(0x0), INT(563), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(563), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-526.89697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(150), UNDEF(0x0), INT(150), UNDEF(0x0), INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41289), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41200), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(166), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41120), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(32), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(32), UNDEF(0x0), 'Game_Point17', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(33), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(33), UNDEF(0x0), 'Game_Point11', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(34), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(34), UNDEF(0x0), 'Game_Point12', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(193), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(35), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(35), UNDEF(0x0), 'Game_Point13', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(195), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(202), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(36), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(36), UNDEF(0x0), 'Game_Point14', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(213), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(37), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(37), UNDEF(0x0), 'Game_Point18', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(213), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(38), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(38), UNDEF(0x0), 'Game_Point15', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(220), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(39), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(39), UNDEF(0x0), 'Game_Point15', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(233), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(40), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(40), UNDEF(0x0), 'Game_Point16', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_3_14', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_3_14', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(49), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(49), UNDEF(0x0), 'Game_Point4', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(72), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(50), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(50), UNDEF(0x0), 'Game_Point5', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(77), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-9.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(99), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(51), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(51), UNDEF(0x0), 'Game_Point6', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(104), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-16.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-11.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(52), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(52), UNDEF(0x0), 'Game_Point10', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(117), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(7), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-13.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(126), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(53), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(53), UNDEF(0x0), 'Game_Point7', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-13.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(54), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(54), UNDEF(0x0), 'Game_Point8', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(143), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-13.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(55), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(55), UNDEF(0x0), 'Game_Point9', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(155), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-13.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(172), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(48), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(48), UNDEF(0x0), 'Game_Point3', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-13.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(197), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3060), UNDEF(0x0), INT(559), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(559), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-526.89697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(600), UNDEF(0x0), INT(600), UNDEF(0x0), INT(600), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41439), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(200), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(569), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41437), UNDEF(0x0), FLOAT(-16.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(220), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(230), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(270), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(559), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(569), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41273), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3069), UNDEF(0x0), INT(568), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(568), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-526.89697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(30), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3061), UNDEF(0x0), INT(560), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(560), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-526.89697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(600), UNDEF(0x0), INT(600), UNDEF(0x0), INT(600), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3052), UNDEF(0x0), INT(551), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(-3.8379993438720703), UNDEF(0x0), FLOAT(2155.931640625), UNDEF(0x0), FLOAT(1.4219999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(250), UNDEF(0x0), INT(250), UNDEF(0x0), INT(250), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_3_15', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41178), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(110), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3062), UNDEF(0x0), INT(561), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(42124), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40435), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3066), UNDEF(0x0), INT(525), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(525), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(561), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40435), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(528), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_11', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_12', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_13', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_14', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(7), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(32), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(33), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(34), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(36), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(37), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(38), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(39), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(48), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(49), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(51), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(52), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(53), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(54), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(55), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(560), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(561), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3055), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3070), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3069), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3062), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(9069), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'chr5001_c49', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'chr5001_c49', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chrx010', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), 'event/ev3my04_14_08_12', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3055), UNDEF(0x0), 'event/ev3my04_14_08_14', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3052), UNDEF(0x0), 'event/ev3my04_14_08_11', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), 'event/ev3my04_14_08_06', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), 'battle/scrl07', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), 'battle/scrl10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), 'battle/scrl09', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3074), UNDEF(0x0), 'battle/scrl02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3075), UNDEF(0x0), 'battle/scrl01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_11', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_12', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_13', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_14', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3056), UNDEF(0x0), 'event/ev3my04_14_08_15', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3057), UNDEF(0x0), 'event/ev3my04_14_08_16', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), 'event/ev3my04_14_08_17', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), 'event/ev3my04_14_08_18', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3060), UNDEF(0x0), 'event/ev3my04_14_08_19', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3061), UNDEF(0x0), 'event/ev3my04_14_08_20', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3062), UNDEF(0x0), 'event/ev3my04_14_08_21', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3064), UNDEF(0x0), 'event/ev3my04_14_08_23', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3066), UNDEF(0x0), 'event/ev3my04_14_08_25', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), 'event/ev3my04_14_08_27', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3069), UNDEF(0x0), 'event/ev3my04_14_08_28', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3070), UNDEF(0x0), 'event/ev3my04_14_08_29', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_3_11', UNDEF(0x0), 'ev_04_14_08_3_11', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_3_12', UNDEF(0x0), 'ev_04_14_08_3_12', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_3_13', UNDEF(0x0), 'ev_04_14_08_3_13', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_3_14', UNDEF(0x0), 'ev_04_14_08_3_14', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_3_15', UNDEF(0x0), 'ev_04_14_08_3_15', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), 'vis3_5013', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), 'vis3_5014', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'vis3_5015', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(16), UNDEF(0x0), 'vis3_5016', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), 'vis3_5018', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'vis3_5019', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), 'vis3_5020', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(1020), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), 'vis3_5115', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), 'vis3_5117', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0), 'vis3_5118', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0), 'vis3_5119', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'Game_Point', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(78.25198364257812), UNDEF(0x0), FLOAT(-526.89697265625), UNDEF(0x0), FLOAT(85.24697875976562), UNDEF(0x0), INT(45), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3055), UNDEF(0x0), INT(554), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-526.89697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3070), UNDEF(0x0), INT(569), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(569), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-526.89697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3074), UNDEF(0x0), INT(573), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(160), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42124), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_3_11', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_3_11', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), INT(546), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Center_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3057), UNDEF(0x0), INT(556), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(556), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(556), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(170), UNDEF(0x0), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_3_12', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_3_12', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(573), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), FLOAT(0.7699999809265137), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(16), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(17), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(18), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(19), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(20), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(21), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(22), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(23), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), 'Game_Point3', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(17), UNDEF(0x0), 'Game_Point4', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), 'Game_Point5', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), 'Game_Point6', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), 'Game_Point7', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), 'Game_Point8', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), 'Game_Point9', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), 'Game_Point10', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.7999999523162842), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(0), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(1), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(2), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(3), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(4), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(5), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(6), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(7), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), 'Game_Point3', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(1), UNDEF(0x0), 'Game_Point4', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), 'Game_Point5', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3), UNDEF(0x0), 'Game_Point6', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(4), UNDEF(0x0), 'Game_Point7', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(5), UNDEF(0x0), 'Game_Point8', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(6), UNDEF(0x0), 'Game_Point9', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(7), UNDEF(0x0), 'Game_Point10', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41366), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_3_13', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_3_13', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3056), UNDEF(0x0), INT(555), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(555), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41620), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(75), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(99), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3064), UNDEF(0x0), INT(563), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(563), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-526.89697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(150), UNDEF(0x0), INT(150), UNDEF(0x0), INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41289), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41200), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(166), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41120), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(32), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(32), UNDEF(0x0), 'Game_Point17', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(33), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(33), UNDEF(0x0), 'Game_Point11', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(34), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(34), UNDEF(0x0), 'Game_Point12', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(193), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(35), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(35), UNDEF(0x0), 'Game_Point13', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(195), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(202), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(36), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(36), UNDEF(0x0), 'Game_Point14', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(213), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(37), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(37), UNDEF(0x0), 'Game_Point18', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(213), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(38), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(38), UNDEF(0x0), 'Game_Point15', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(220), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(39), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(39), UNDEF(0x0), 'Game_Point15', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(233), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(40), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(40), UNDEF(0x0), 'Game_Point16', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_3_14', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_04_14_08_3_14', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(49), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(49), UNDEF(0x0), 'Game_Point4', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(72), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(50), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(50), UNDEF(0x0), 'Game_Point5', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(77), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-9.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(99), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(51), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(51), UNDEF(0x0), 'Game_Point6', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(104), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-16.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-11.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(52), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(52), UNDEF(0x0), 'Game_Point10', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(117), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(7), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-13.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(126), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(53), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(53), UNDEF(0x0), 'Game_Point7', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-13.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(54), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(54), UNDEF(0x0), 'Game_Point8', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(143), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-13.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(55), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(55), UNDEF(0x0), 'Game_Point9', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(155), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-13.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(172), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3059), UNDEF(0x0), INT(48), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(48), UNDEF(0x0), 'Game_Point3', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-13.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(197), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3060), UNDEF(0x0), INT(559), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(559), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-526.89697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(600), UNDEF(0x0), INT(600), UNDEF(0x0), INT(600), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41282), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41439), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(200), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(569), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41437), UNDEF(0x0), FLOAT(-16.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(220), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(230), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(270), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(554), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(559), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(569), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41273), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3069), UNDEF(0x0), INT(568), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(568), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-526.89697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(30), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3061), UNDEF(0x0), INT(560), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(560), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-526.89697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(600), UNDEF(0x0), INT(600), UNDEF(0x0), INT(600), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3052), UNDEF(0x0), INT(551), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(-3.8379993438720703), UNDEF(0x0), FLOAT(2155.931640625), UNDEF(0x0), FLOAT(1.4219999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(250), UNDEF(0x0), INT(250), UNDEF(0x0), INT(250), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_3_15', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41178), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(110), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3062), UNDEF(0x0), INT(561), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(42124), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40435), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3066), UNDEF(0x0), INT(525), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(525), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(561), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40435), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(528), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_11', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_12', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_13', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'AniEv_04_14_08_3_14', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40321), UNDEF(0x0), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(7), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(21), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(22), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(32), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(33), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(34), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(36), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(37), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(38), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(39), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(48), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(49), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(51), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(52), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(53), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(54), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(55), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(560), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(561), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3055), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3070), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3058), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3068), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3069), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3062), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

#Instructions MayaEvent04_14_08_3

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("chr_is_exist", [INT(40611)])
    JumpWhenFalse("Loc_26", LoadResult(0))
    CallFunction("chr_set_flag", [INT(40611), INT(1)])

    Label("Loc_26")

    JumpWhenFalse("Loc_27", LoadVar("PARAM_1"))
    CallFunction("EVENT_BEGIN", [INT(9069)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_create", [INT(40321), 'chr5001_c49', '', INT(0)])
    CallFunction("chr_change_skin", [INT(40321), 'chr5001_c49', INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chrx010', '', or1(or1(INT(2), INT(8)), INT(16))])
    CallFunction("event_entry_chr", [INT(40321), INT(0), INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3053), 'event/ev3my04_14_08_12', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3055), 'event/ev3my04_14_08_14', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3052), 'event/ev3my04_14_08_11', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3047), 'event/ev3my04_14_08_06', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3071), 'battle/scrl07', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3072), 'battle/scrl10', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3073), 'battle/scrl09', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3074), 'battle/scrl02', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3075), 'battle/scrl01', INT(1)])
    CallFunction("fade_in", [INT(0), INT(0), FLOAT(0.0), INT(0)])

    Label("Loc_27")

    JumpWhenFalse("Loc_28", LoadVar("PARAM_0"))
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_3_11'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_3_12'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_3_13'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_3_14'])
    CallFunction("effect_load", [INT(65535), INT(3056), 'event/ev3my04_14_08_15', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3057), 'event/ev3my04_14_08_16', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3058), 'event/ev3my04_14_08_17', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3059), 'event/ev3my04_14_08_18', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3060), 'event/ev3my04_14_08_19', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3061), 'event/ev3my04_14_08_20', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3062), 'event/ev3my04_14_08_21', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3064), 'event/ev3my04_14_08_23', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3066), 'event/ev3my04_14_08_25', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3068), 'event/ev3my04_14_08_27', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3069), 'event/ev3my04_14_08_28', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3070), 'event/ev3my04_14_08_29', INT(1)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_3_11', 'ev_04_14_08_3_11', INT(3)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_3_12', 'ev_04_14_08_3_12', INT(3)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_3_13', 'ev_04_14_08_3_13', INT(3)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_3_14', 'ev_04_14_08_3_14', INT(3)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_3_15', 'ev_04_14_08_3_15', INT(3)])
    CallFunction("portrait_create", [INT(13), 'vis3_5013', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(14), 'vis3_5014', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(15), 'vis3_5015', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(16), 'vis3_5016', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(18), 'vis3_5018', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(19), 'vis3_5019', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(20), 'vis3_5020', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("end_async", [])

    Label("Loc_28")

    JumpWhenFalse("Loc_29", or2(equal(LoadVar("PARAM_1"), INT(0)), equal(LoadVar("PARAM_0"), INT(1))))
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_29")

    JumpWhenFalse("Loc_30", LoadVar("PARAM_1"))
    CallFunction("SOUND_PLAY_BGM", [INT(1020), INT(2), INT(0), FLOAT(0.0), add(INT(370000), multiply(add(FLOAT(63.66749572753906), FLOAT(16.467193603515625)), INT(48000))), INT(0), INT(244)])
    CallFunction("start_timer", [])

    Label("Loc_30")

    CallFunction("portrait_create", [INT(26), 'vis3_5115', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(27), 'vis3_5117', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(28), 'vis3_5118', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(29), 'vis3_5119', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("fade_out", [INT(0), INT(1), INT(1), INT(2)])
    CallFunction("map_change_env", [INT(1)])
    CallFunction("chr_face", [INT(40321), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    CallFunction("chr_set_flag", [INT(40321), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_shadow_dir", [FLOAT(0.5), INT(-1), INT(-1)])
    CallFunction("chr_reset_light_rot", [INT(-1)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [FLOAT(1.0), FLOAT(20.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_blur_level", [INT(3), FLOAT(0.0), INT(3)])
    CallFunction("event_maya_scene_attach_camera", ['gameCamera', INT(3), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(40321), 'Game_Point', INT(3)])
    CallFunction("event_maya_scene_set_origin", [INT(65535), FLOAT(78.25198364257812), FLOAT(-526.89697265625), FLOAT(85.24697875976562), INT(45), INT(3)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'カット11_手を胸にやるアニエス ')
    POP2(2)
    CallFunction("effect_play", [INT(65535), INT(3055), INT(554), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(554), INT(0), FLOAT(-526.89697265625), INT(0), INT(0), INT(0), INT(0), INT(25), INT(25), INT(25)])
    CallFunction("effect_set_speed", [INT(65535), INT(554), FLOAT(0.5), INT(0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(554), INT(0), FLOAT(0.6999998092651367), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3070), INT(569), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(569), INT(0), FLOAT(-526.89697265625), INT(0), INT(0), INT(0), INT(0), INT(25), INT(25), INT(25)])
    CallFunction("effect_play", [INT(65535), INT(3074), INT(573), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(573), FLOAT(0.5999999046325684), FLOAT(0.5999999046325684), INT(0), INT(0), INT(0), INT(160), INT(1), INT(1), INT(1)])
    CallFunction("effect_set_color", [INT(65535), INT(573), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.3999999761581421), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3073), INT(572), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(572), FLOAT(-0.5999999046325684), FLOAT(-0.5999999046325684), INT(0), INT(0), INT(0), INT(-20), INT(1), INT(1), INT(1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(42124), FLOAT(-6.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("portrait_show", [INT(26)])
    CallFunction("fade_in", [FLOAT(0.5), INT(1), INT(0), INT(2)])
    CallFunction("chr_reset_flag", [INT(40321), INT(2)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_3_11', INT(3)])
    Command("SetAnimation", [INT(40321), INT(2), 'AniEv_04_14_08_3_11', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(40321), INT(1), INT(1)])
    CallFunction("chr_update", [INT(40321)])
    CallFunction("effect_play", [INT(65535), INT(3047), INT(546), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(546), INT(40321), INT(0), FLOAT(0.1499999761581421), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'Center_Point', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_play", [INT(65535), INT(3057), INT(556), INT(128), FLOAT(3.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(556), INT(40321), INT(0), INT(0), INT(0), INT(0), INT(-90), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("wait_timer", [subtract(FLOAT(83.85479736328125), multiply(LoadVar("PARAM_1"), add(FLOAT(63.66749572753906), FLOAT(16.467193603515625))))])
    CallFunction("effect_stop", [INT(65535), INT(556), INT(0), FLOAT(0.0)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'カット12_深呼吸するアニエス ')
    POP2(2)
    CallFunction("chr_reset_flag", [INT(40321), INT(2)])
    CallFunction("effect_set_alpha", [INT(65535), INT(572), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(573), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_transform", [INT(65535), INT(573), FLOAT(0.5999999046325684), FLOAT(0.5999999046325684), INT(0), INT(0), INT(0), INT(170), INT(2), INT(1), INT(1)])
    CallFunction("effect_set_transform", [INT(65535), INT(572), FLOAT(-0.5999999046325684), FLOAT(-0.5999999046325684), INT(0), INT(0), INT(0), INT(-10), INT(2), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_3_12', INT(3)])
    Command("SetAnimation", [INT(40321), INT(2), 'AniEv_04_14_08_3_12', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(40321), INT(15), INT(1)])
    CallFunction("wait_timer", [subtract(FLOAT(86.15530395507812), multiply(LoadVar("PARAM_1"), add(FLOAT(63.66749572753906), FLOAT(16.467193603515625))))])
    CallFunction("effect_stop", [INT(65535), INT(573), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(572), INT(0), FLOAT(0.0)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'カット13_アニエスが空に舞い上がる ')
    POP2(2)
    CallFunction("screen_dof_set_blur_level", [FLOAT(0.5), FLOAT(0.0), INT(3)])
    CallFunction("effect_set_speed", [INT(65535), INT(554), FLOAT(0.7699999809265137), INT(0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(16), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(17), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(18), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(19), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(20), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(21), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(22), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(23), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(16), 'Game_Point3', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(17), 'Game_Point4', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(18), 'Game_Point5', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(19), 'Game_Point6', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(20), 'Game_Point7', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(21), 'Game_Point8', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(22), 'Game_Point9', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(23), 'Game_Point10', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(16), multiply(FLOAT(0.11100000143051147), INT(0)), FLOAT(0.5), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(17), multiply(FLOAT(0.11100000143051147), INT(2)), FLOAT(0.5), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(18), multiply(FLOAT(0.11100000143051147), FLOAT(2.5)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(19), multiply(FLOAT(0.11100000143051147), INT(3)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(20), multiply(FLOAT(0.11100000143051147), INT(4)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(21), multiply(FLOAT(0.11100000143051147), INT(5)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(22), multiply(FLOAT(0.11100000143051147), INT(6)), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(23), multiply(FLOAT(0.11100000143051147), INT(8)), FLOAT(0.7999999523162842), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3068), INT(0), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3068), INT(1), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3068), INT(2), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3068), INT(3), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3068), INT(4), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3068), INT(5), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3068), INT(6), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3068), INT(7), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(0), 'Game_Point3', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(1), 'Game_Point4', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(2), 'Game_Point5', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(3), 'Game_Point6', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(4), 'Game_Point7', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(5), 'Game_Point8', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(6), 'Game_Point9', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(7), 'Game_Point10', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("sound_play_se", [INT(41366), FLOAT(0.0), INT(2), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_reset_flag", [INT(40321), INT(2)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_3_13', INT(3)])
    Command("SetAnimation", [INT(40321), INT(2), 'AniEv_04_14_08_3_13', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(40321), INT(1), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(20), INT(0)])
    CallFunction("portrait_hide", [INT(26)])
    CallFunction("effect_play", [INT(65535), INT(3056), INT(555), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(555), INT(40321), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("sound_play_se", [INT(41620), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(75), INT(0)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(99), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3064), INT(563), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(563), INT(0), FLOAT(-526.89697265625), INT(0), INT(0), INT(0), INT(0), INT(150), INT(150), INT(150)])
    CallFunction("sound_play_se", [INT(41289), FLOAT(-2.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41125), FLOAT(4.0), INT(0), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41200), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(115), INT(0)])
    CallFunction("portrait_show", [INT(13)])
    CallFunction("portrait_show", [INT(27)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(140), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(546), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(166), INT(0)])
    CallFunction("sound_play_se", [INT(41120), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3058), INT(32), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(32), 'Game_Point17', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(169), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3058), INT(33), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(33), 'Game_Point11', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(182), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3058), INT(34), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(34), 'Game_Point12', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(185), INT(0)])
    CallFunction("portrait_hide", [INT(13)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(193), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3058), INT(35), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(35), 'Game_Point13', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(195), INT(0)])
    CallFunction("portrait_show", [INT(14)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(202), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3058), INT(36), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(36), 'Game_Point14', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(213), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3058), INT(37), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(37), 'Game_Point18', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(213), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3058), INT(38), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(38), 'Game_Point15', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(220), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3058), INT(39), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(39), 'Game_Point15', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(233), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3058), INT(40), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(40), 'Game_Point16', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), or1(INT(3), INT(256)), INT(3)])
    CallFunction("wait_timer", [subtract(FLOAT(94.32369995117188), multiply(LoadVar("PARAM_1"), add(FLOAT(63.66749572753906), FLOAT(16.467193603515625))))])
    CallFunction("portrait_hide", [INT(14)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'カット14_時計の針のエフェクトが展開 ')
    POP2(2)
    CallFunction("chr_reset_flag", [INT(40321), INT(2)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_3_14', INT(3)])
    Command("SetAnimation", [INT(40321), INT(2), 'AniEv_04_14_08_3_14', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(40321), INT(1), INT(1)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(40321), FLOAT(0.0), FLOAT(0.0), '', INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(546), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(10), INT(0)])
    CallFunction("portrait_show", [INT(15)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(25), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3059), INT(49), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(49), 'Game_Point4', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(30), INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(1), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("sound_play_se", [INT(41282), FLOAT(-8.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-7.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(72), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3059), INT(50), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(50), 'Game_Point5', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(77), INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(2), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("sound_play_se", [INT(41282), FLOAT(-12.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-9.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(80), INT(0)])
    CallFunction("portrait_hide", [INT(15)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(90), INT(0)])
    CallFunction("portrait_show", [INT(16)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(99), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3059), INT(51), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(51), 'Game_Point6', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(104), INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(3), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("sound_play_se", [INT(41282), FLOAT(-16.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-11.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(112), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3059), INT(52), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(52), 'Game_Point10', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(115), INT(0)])
    CallFunction("portrait_hide", [INT(27)])
    CallFunction("portrait_show", [INT(28)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(117), INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(7), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("sound_play_se", [INT(41282), FLOAT(-18.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-13.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(126), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3059), INT(53), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(53), 'Game_Point7', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(131), INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(4), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("sound_play_se", [INT(41282), FLOAT(-18.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-13.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(138), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3059), INT(54), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(54), 'Game_Point8', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(140), INT(0)])
    CallFunction("portrait_hide", [INT(16)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(143), INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(5), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("sound_play_se", [INT(41282), FLOAT(-18.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-13.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(150), INT(0)])
    CallFunction("portrait_show", [INT(18)])
    CallFunction("effect_play", [INT(65535), INT(3059), INT(55), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(55), 'Game_Point9', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(155), INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(6), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("sound_play_se", [INT(41282), FLOAT(-18.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-13.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(172), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3059), INT(48), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(48), 'Game_Point3', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), FLOAT(1.8999996185302734), or1(INT(3), INT(256)), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(177), INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(0), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("sound_play_se", [INT(41282), FLOAT(-18.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-13.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(197), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3060), INT(559), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(559), INT(0), FLOAT(-526.89697265625), INT(0), INT(0), INT(0), INT(0), INT(600), INT(600), INT(600)])
    CallFunction("sound_play_se", [INT(41282), FLOAT(-10.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-7.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41439), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(200), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(569), FLOAT(0.5999999046325684), INT(1), INT(1), INT(1), INT(0)])
    CallFunction("sound_play_se", [INT(41437), FLOAT(-16.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(220), INT(0)])
    CallFunction("portrait_hide", [INT(18)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(230), INT(0)])
    CallFunction("portrait_show", [INT(19)])
    CallFunction("chr_wait_animeclip_frame", [INT(40321), INT(270), INT(0)])
    CallFunction("portrait_hide", [INT(28)])
    CallFunction("portrait_show", [INT(29)])
    CallFunction("wait_timer", [subtract(FLOAT(103.65902709960938), multiply(LoadVar("PARAM_1"), add(FLOAT(63.66749572753906), FLOAT(16.467193603515625))))])
    CallFunction("chr_set_dynamic_bone_influence", [INT(40321), FLOAT(1.0), FLOAT(0.0), '', INT(0)])
    CallFunction("portrait_hide", [INT(19)])
    CallFunction("effect_stop", [INT(65535), INT(546), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(554), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(559), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(569), INT(0), FLOAT(0.0)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'カット15_時空が歪んでいく ')
    POP2(2)
    CallFunction("chr_set_flag", [INT(40321), INT(2)])
    CallFunction("sound_play_se", [INT(41273), FLOAT(-8.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3069), INT(568), INT(128), FLOAT(0.09999999403953552), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(568), INT(0), FLOAT(-526.89697265625), INT(0), INT(0), INT(0), INT(0), INT(30), INT(30), INT(30)])
    CallFunction("effect_play", [INT(65535), INT(3061), INT(560), INT(128), FLOAT(0.09999999403953552), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(560), INT(0), FLOAT(-526.89697265625), INT(0), INT(0), INT(0), INT(0), INT(600), INT(600), INT(600)])
    CallFunction("effect_play", [INT(65535), INT(3052), INT(551), INT(128), FLOAT(0.09999999403953552), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(551), FLOAT(-3.8379993438720703), FLOAT(2155.931640625), FLOAT(1.4219999313354492), INT(0), INT(0), INT(0), INT(250), INT(250), INT(250)])
    CallFunction("effect_set_color", [INT(65535), INT(551), FLOAT(10.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_3_15', INT(3)])
    CallFunction("chr_play_animeclip", [LoadVar("VAR_2"), 'wait', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(10), INT(0)])
    CallFunction("portrait_show", [INT(20)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(60), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(551), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(2.0), INT(0)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41178), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(110), INT(0)])
    CallFunction("sound_play_se", [INT(41125), FLOAT(8.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(120), INT(0)])
    CallFunction("portrait_hide", [INT(20)])
    CallFunction("effect_play", [INT(65535), INT(3062), INT(561), INT(128), FLOAT(0.09999999403953552), INT(-1)])
    CallFunction("sound_stop_se", [INT(42124), INT(1)])
    CallFunction("sound_play_se", [INT(40435), FLOAT(-4.0), FLOAT(0.5), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), subtract(INT(194), INT(15)), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3066), INT(525), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(525), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(561), FLOAT(0.0), FLOAT(0.25), INT(0)])
    CallFunction("sound_stop_se", [INT(40435), INT(1)])
    CallFunction("wait_timer", [subtract(FLOAT(110.1270751953125), multiply(LoadVar("PARAM_1"), add(FLOAT(63.66749572753906), FLOAT(16.467193603515625))))])
    CallFunction("effect_stop", [INT(65535), INT(525), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(528), INT(0), FLOAT(0.0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(1), FLOAT(1.0), INT(2)])
    CallFunction("portrait_hide", [INT(29)])
    CallFunction("event_maya_scene_detach_chr", [INT(40321), INT(3)])
    CallFunction("event_maya_scene_release", [INT(3)])
    CallFunction("chr_reset_flag", [INT(40321), or1(or1(INT(8), INT(16)), INT(2))])
    CallFunction("chr_release_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_3_11'])
    CallFunction("chr_release_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_3_12'])
    CallFunction("chr_release_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_3_13'])
    CallFunction("chr_release_animeclip_by_anifunc", [INT(40321), 'AniEv_04_14_08_3_14'])
    CallFunction("chr_face", [INT(40321), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    Command("SetAnimation", [INT(40321), INT(2), 'DefaultFace', INT(0)])
    CallFunction("screen_dof_set_focus_range", [INT(0), INT(10), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(0)])
    CallFunction("portrait_release", [INT(13)])
    CallFunction("portrait_release", [INT(14)])
    CallFunction("portrait_release", [INT(15)])
    CallFunction("portrait_release", [INT(16)])
    CallFunction("portrait_release", [INT(18)])
    CallFunction("portrait_release", [INT(19)])
    CallFunction("portrait_release", [INT(20)])
    CallFunction("portrait_release", [INT(27)])
    CallFunction("portrait_release", [INT(28)])
    CallFunction("portrait_release", [INT(29)])
    CallFunction("effect_stop", [INT(65535), INT(0), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(1), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(2), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(3), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(4), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(5), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(6), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(7), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(16), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(17), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(18), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(19), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(20), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(21), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(22), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(23), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(32), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(33), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(34), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(35), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(36), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(37), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(38), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(39), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(48), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(49), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(50), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(51), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(52), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(53), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(54), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(55), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(546), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(560), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(561), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(551), INT(0), FLOAT(0.0)])
    CallFunction("get_timer", [])
    AssignVar("VAR_3", LoadResult(0))
    AssignVar("VAR_4", 'タイマー終了 ')
    POP2(2)
    JumpWhenFalse("Loc_31", LoadVar("PARAM_1"))
    CallFunction("stop_timer", [])
    CallFunction("effect_release", [INT(65535), INT(3053), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3055), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3070), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3058), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3068), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3069), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3062), INT(0)])
    CallFunction("fade_in", [FLOAT(0.5), INT(1), INT(0), INT(2)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("SelectScene", [INT(2)])

    Label("Loc_31")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3d0bf
    set_current_function("MayaEvent04_14_08_4")
    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(9070), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c15', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002_c15', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5003_c15', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chrx010', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), 'chr0500', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), 'chr0501b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'chr0502', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), 'chr0503a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), 'chr0503b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), 'chr0510', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), 'chr0513_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), 'chr0520_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), 'chr0532a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), 'chr0610', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), 'chr0705', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), 'chr0715', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), 'chr5409', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), 'chr5502', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), 'chr5503', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), 'chr5513_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), 'chr5513a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), 'chr5541b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), 'chr5570b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), 'chr5601', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), 'chr5670', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), 'chr5675a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), 'chr5705a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), 'chr5735_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3066), UNDEF(0x0), 'event/ev3my04_14_08_25', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3069), UNDEF(0x0), 'event/ev3my04_14_08_28', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3065), UNDEF(0x0), 'event/ev3my04_14_08_24', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3075), UNDEF(0x0), 'battle/scrl01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_16', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_16', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_16', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_17', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_18', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_18', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_4_16', UNDEF(0x0), 'ev_04_14_08_4_16', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_4_17', UNDEF(0x0), 'ev_04_14_08_4_17', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_4_18', UNDEF(0x0), 'ev_04_14_08_4_18', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3063), UNDEF(0x0), 'event/ev3my04_14_08_22', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3067), UNDEF(0x0), 'event/ev3my04_14_08_26', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), 'vis3_5017', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(1020), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_5120', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), 'vis3_5121', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(254.333984375), UNDEF(0x0), FLOAT(-121.99197387695312), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42124), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6659998893737793), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3069), UNDEF(0x0), INT(568), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(568), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.989999771118164), UNDEF(0x0), FLOAT(-119.8499755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(568), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3063), UNDEF(0x0), INT(562), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3075), UNDEF(0x0), INT(574), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), FLOAT(2.158999443054199), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(345.73193359375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), FLOAT(-1.9730000495910645), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(346.0859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-9.556999206542969), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(342.7340087890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), FLOAT(2.807999610900879), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(337.4239501953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), FLOAT(-1.1770000457763672), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(344.56201171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), FLOAT(-15.11199951171875), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(322.8199462890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), FLOAT(-5.647998809814453), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(346.8428955078125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), FLOAT(-5.538000106811523), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(330.677001953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), FLOAT(-16.25), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(298.8909912109375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), FLOAT(-10.738998413085938), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(327.8699951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), FLOAT(-2.6539993286132812), UNDEF(0x0), FLOAT(6.123998641967773), UNDEF(0x0), FLOAT(326.2379150390625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), FLOAT(-4.930999755859375), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(278.972900390625), UNDEF(0x0), FLOAT(125.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), FLOAT(-5.6529998779296875), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(339.3709716796875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), FLOAT(-3.293999671936035), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(335.4639892578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), FLOAT(2.3309993743896484), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(331.3590087890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), FLOAT(-6.546998977661133), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(321.9630126953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), FLOAT(-5.701000213623047), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(343.034912109375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), FLOAT(-3.177000045776367), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(288.4249267578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), FLOAT(-9.437999725341797), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(319.386962890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), FLOAT(-3.5809993743896484), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(298.6549072265625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), FLOAT(-20.51300048828125), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(315.574951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), FLOAT(-9.018997192382812), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(337.3369140625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), FLOAT(-2.421999931335449), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(314.7989501953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), FLOAT(-12.289997100830078), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(337.14697265625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15001), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15003), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15004), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15005), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15006), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo3Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15007), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKatatedakiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15008), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15009), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15010), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15011), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15012), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15014), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15015), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15016), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15017), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15018), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo3Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15019), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKatatedakiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15021), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo3Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15022), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15023), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_4_16', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_4_16', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_4_16', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_4_16', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15003), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15004), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15021), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15023), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15000), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15001), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15006), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15012), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(246), UNDEF(0x0), 'sound.EvFootSE_01', UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(40457), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15016), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(40367), UNDEF(0x0), FLOAT(-15.0), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(246), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), FLOAT(-3.5219993591308594), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(349.0458984375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), FLOAT(-1.9730000495910645), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(346.0859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-9.556999206542969), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(342.7340087890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), FLOAT(2.807999610900879), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(337.4239501953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), FLOAT(-10.83199691772461), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(345.1669921875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), FLOAT(-15.11199951171875), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(322.8199462890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), FLOAT(-5.647998809814453), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(351.9229736328125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), FLOAT(-5.538000106811523), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(330.677001953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), FLOAT(-21.570999145507812), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(344.625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), FLOAT(-10.738998413085938), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(327.8699951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), FLOAT(-2.6539993286132812), UNDEF(0x0), FLOAT(6.123998641967773), UNDEF(0x0), FLOAT(326.2379150390625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), FLOAT(-17.203994750976562), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(341.5050048828125), UNDEF(0x0), FLOAT(125.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), FLOAT(-5.6529998779296875), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(336.9039306640625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), FLOAT(-3.293999671936035), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(335.4639892578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), FLOAT(-18.604995727539062), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(326.98095703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), FLOAT(-6.546998977661133), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(321.9630126953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), FLOAT(-5.701000213623047), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(342.0379638671875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), FLOAT(-24.39299774169922), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(329.2579345703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), FLOAT(-9.437999725341797), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(319.386962890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), FLOAT(-17.60399627685547), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(336.1859130859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), FLOAT(-20.51300048828125), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(315.574951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), FLOAT(-9.018997192382812), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(333.2999267578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), FLOAT(-2.421999931335449), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(314.7989501953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), FLOAT(-12.289997100830078), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(337.14697265625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_4_17', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_4_17', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvFootSE_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15001), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15008), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15016), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15011), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15019), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15012), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15021), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15007), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-16.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(36), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15017), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15009), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15023), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(66), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15010), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15005), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(84), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15018), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15022), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(108), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15020), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15015), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42010), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(135), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(42124), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(42010), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), FLOAT(-0.5989999771118164), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(353.031982421875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), FLOAT(7.640998840332031), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(350.0718994140625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-4.170000076293945), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(335.8319091796875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), FLOAT(-12.680999755859375), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(347.06689453125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), FLOAT(-6.959999084472656), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(327.0419921875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), FLOAT(-5.49799919128418), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(326.805908203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), FLOAT(-4.737998962402344), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(345.5999755859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), FLOAT(4.076000213623047), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(334.6629638671875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), FLOAT(13.116996765136719), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(354.138916015625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), FLOAT(-1.125), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(331.85595703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), FLOAT(6.959999084472656), UNDEF(0x0), FLOAT(6.123998641967773), UNDEF(0x0), FLOAT(330.2239990234375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), FLOAT(-7.590000152587891), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(345.490966796875), UNDEF(0x0), FLOAT(125.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), FLOAT(3.9609994888305664), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(340.8900146484375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), FLOAT(6.319999694824219), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(339.449951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), FLOAT(10.006999969482422), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(328.52099609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), FLOAT(3.0669994354248047), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(325.948974609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), FLOAT(3.9130001068115234), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(346.02392578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), FLOAT(13.522998809814453), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(337.89599609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), FLOAT(-1.2489995956420898), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(327.2469482421875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), FLOAT(-7.989999771118164), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(340.1719970703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), FLOAT(8.56399917602539), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(339.2489013671875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), FLOAT(0.5950000286102295), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(337.2860107421875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), FLOAT(5.142999649047852), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(330.5269775390625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), FLOAT(-2.675999641418457), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(341.1329345703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_4_18', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_4_18', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_4_18', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(40366), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15022), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15003), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15004), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15006), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15013), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15014), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3067), UNDEF(0x0), INT(526), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(526), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0007999998051673174), UNDEF(0x0), INT(10), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), 'Right_eye', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41402), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(38), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3066), UNDEF(0x0), INT(525), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(525), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(528), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(40366), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(562), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(568), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_16', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_16', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_16', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_17', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_18', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_18', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(9070), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c15', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002_c15', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5003_c15', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chrx010', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), 'chr0500', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), 'chr0501b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'chr0502', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), 'chr0503a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), 'chr0503b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), 'chr0510', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), 'chr0513_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), 'chr0520_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), 'chr0532a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), 'chr0610', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), 'chr0705', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), 'chr0715', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), 'chr5409', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), 'chr5502', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), 'chr5503', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), 'chr5513_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), 'chr5513a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), 'chr5541b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), 'chr5570b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), 'chr5601', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), 'chr5670', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), 'chr5675a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), 'chr5705a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), 'chr5735_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3066), UNDEF(0x0), 'event/ev3my04_14_08_25', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3069), UNDEF(0x0), 'event/ev3my04_14_08_28', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3065), UNDEF(0x0), 'event/ev3my04_14_08_24', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3075), UNDEF(0x0), 'battle/scrl01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_16', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_16', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_16', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_17', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_18', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_18', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_4_16', UNDEF(0x0), 'ev_04_14_08_4_16', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_4_17', UNDEF(0x0), 'ev_04_14_08_4_17', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_08_4_18', UNDEF(0x0), 'ev_04_14_08_4_18', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3063), UNDEF(0x0), 'event/ev3my04_14_08_22', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3067), UNDEF(0x0), 'event/ev3my04_14_08_26', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), 'vis3_5017', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(1020), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_5120', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), 'vis3_5121', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(254.333984375), UNDEF(0x0), FLOAT(-121.99197387695312), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42124), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6659998893737793), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3069), UNDEF(0x0), INT(568), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(568), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.989999771118164), UNDEF(0x0), FLOAT(-119.8499755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(568), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3063), UNDEF(0x0), INT(562), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3075), UNDEF(0x0), INT(574), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), FLOAT(2.158999443054199), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(345.73193359375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), FLOAT(-1.9730000495910645), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(346.0859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-9.556999206542969), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(342.7340087890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), FLOAT(2.807999610900879), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(337.4239501953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), FLOAT(-1.1770000457763672), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(344.56201171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), FLOAT(-15.11199951171875), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(322.8199462890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), FLOAT(-5.647998809814453), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(346.8428955078125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), FLOAT(-5.538000106811523), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(330.677001953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), FLOAT(-16.25), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(298.8909912109375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), FLOAT(-10.738998413085938), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(327.8699951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), FLOAT(-2.6539993286132812), UNDEF(0x0), FLOAT(6.123998641967773), UNDEF(0x0), FLOAT(326.2379150390625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), FLOAT(-4.930999755859375), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(278.972900390625), UNDEF(0x0), FLOAT(125.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), FLOAT(-5.6529998779296875), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(339.3709716796875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), FLOAT(-3.293999671936035), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(335.4639892578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), FLOAT(2.3309993743896484), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(331.3590087890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), FLOAT(-6.546998977661133), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(321.9630126953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), FLOAT(-5.701000213623047), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(343.034912109375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), FLOAT(-3.177000045776367), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(288.4249267578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), FLOAT(-9.437999725341797), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(319.386962890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), FLOAT(-3.5809993743896484), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(298.6549072265625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), FLOAT(-20.51300048828125), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(315.574951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), FLOAT(-9.018997192382812), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(337.3369140625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), FLOAT(-2.421999931335449), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(314.7989501953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), FLOAT(-12.289997100830078), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(337.14697265625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15001), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15003), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15004), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15005), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15006), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo3Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15007), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKatatedakiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15008), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15009), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15010), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15011), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15012), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15014), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15015), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15016), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15017), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15018), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo3Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15019), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKatatedakiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15021), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo3Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15022), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15023), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_4_16', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_4_16', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_4_16', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_4_16', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15003), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15004), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15021), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15023), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15000), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15001), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15006), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15012), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(246), UNDEF(0x0), 'sound.EvFootSE_01', UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(40457), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15016), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(40367), UNDEF(0x0), FLOAT(-15.0), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(246), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), FLOAT(-3.5219993591308594), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(349.0458984375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), FLOAT(-1.9730000495910645), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(346.0859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-9.556999206542969), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(342.7340087890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), FLOAT(2.807999610900879), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(337.4239501953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), FLOAT(-10.83199691772461), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(345.1669921875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), FLOAT(-15.11199951171875), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(322.8199462890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), FLOAT(-5.647998809814453), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(351.9229736328125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), FLOAT(-5.538000106811523), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(330.677001953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), FLOAT(-21.570999145507812), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(344.625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), FLOAT(-10.738998413085938), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(327.8699951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), FLOAT(-2.6539993286132812), UNDEF(0x0), FLOAT(6.123998641967773), UNDEF(0x0), FLOAT(326.2379150390625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), FLOAT(-17.203994750976562), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(341.5050048828125), UNDEF(0x0), FLOAT(125.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), FLOAT(-5.6529998779296875), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(336.9039306640625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), FLOAT(-3.293999671936035), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(335.4639892578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), FLOAT(-18.604995727539062), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(326.98095703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), FLOAT(-6.546998977661133), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(321.9630126953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), FLOAT(-5.701000213623047), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(342.0379638671875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), FLOAT(-24.39299774169922), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(329.2579345703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), FLOAT(-9.437999725341797), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(319.386962890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), FLOAT(-17.60399627685547), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(336.1859130859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), FLOAT(-20.51300048828125), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(315.574951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), FLOAT(-9.018997192382812), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(333.2999267578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), FLOAT(-2.421999931335449), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(314.7989501953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), FLOAT(-12.289997100830078), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(337.14697265625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_4_17', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_4_17', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvFootSE_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15001), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15008), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15016), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15011), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15019), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15012), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15021), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15007), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-16.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(36), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15017), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15009), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15023), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(66), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15010), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15005), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(84), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15018), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15022), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(108), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15020), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15015), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42010), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(135), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(42124), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(574), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(42010), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15000), UNDEF(0x0), FLOAT(-0.5989999771118164), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(353.031982421875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0), FLOAT(7.640998840332031), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(350.0718994140625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-4.170000076293945), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(335.8319091796875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), FLOAT(-12.680999755859375), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(347.06689453125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0), FLOAT(-6.959999084472656), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(327.0419921875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0), FLOAT(-5.49799919128418), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(326.805908203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0), FLOAT(-4.737998962402344), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(345.5999755859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0), FLOAT(4.076000213623047), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(334.6629638671875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0), FLOAT(13.116996765136719), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(354.138916015625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0), FLOAT(-1.125), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(331.85595703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0), FLOAT(6.959999084472656), UNDEF(0x0), FLOAT(6.123998641967773), UNDEF(0x0), FLOAT(330.2239990234375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0), FLOAT(-7.590000152587891), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(345.490966796875), UNDEF(0x0), FLOAT(125.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0), FLOAT(3.9609994888305664), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(340.8900146484375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0), FLOAT(6.319999694824219), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(339.449951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0), FLOAT(10.006999969482422), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(328.52099609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0), FLOAT(3.0669994354248047), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(325.948974609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0), FLOAT(3.9130001068115234), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(346.02392578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0), FLOAT(13.522998809814453), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(337.89599609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0), FLOAT(-1.2489995956420898), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(327.2469482421875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0), FLOAT(-7.989999771118164), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(340.1719970703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0), FLOAT(8.56399917602539), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(339.2489013671875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0), FLOAT(0.5950000286102295), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(337.2860107421875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0), FLOAT(5.142999649047852), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(330.5269775390625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0), FLOAT(-2.675999641418457), UNDEF(0x0), FLOAT(5.996999740600586), UNDEF(0x0), FLOAT(341.1329345703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_08_4_18', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_4_18', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_04_14_08_4_18', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(40366), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15022), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15003), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15004), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15006), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15013), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15014), UNDEF(0x0), INT(0), UNDEF(0x0), 'MayaEvent04_14_08_4ChrDissapear', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3067), UNDEF(0x0), INT(526), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(526), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0007999998051673174), UNDEF(0x0), INT(10), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), 'Right_eye', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41402), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(38), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3066), UNDEF(0x0), INT(525), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(525), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(528), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(40366), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(562), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(568), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_16', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_16', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_16', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_17', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_18', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_04_14_08_4_18', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15001), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15005), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15006), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15009), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15010), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15011), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15012), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15013), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15014), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15015), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15016), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15017), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15018), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15019), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15020), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15021), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15022), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(15023), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions MayaEvent04_14_08_4

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(3))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(2))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("chr_is_exist", [INT(40611)])
    JumpWhenFalse("Loc_32", LoadResult(0))
    CallFunction("chr_set_flag", [INT(40611), INT(1)])

    Label("Loc_32")

    JumpWhenFalse("Loc_33", LoadVar("PARAM_1"))
    CallFunction("EVENT_BEGIN", [INT(9070)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_6", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_6")
    AssignVar("VAR_6", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_6")
    AssignVar("VAR_6", add(INT(40000), INT(103)))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr0000_c15', '', INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_3"), 'chr0002_c15', '', INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_4"), 'chr5003_c15', '', INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_5"), 'chrx010', '', INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_2"), INT(0), INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_3"), INT(0), INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_4"), INT(0), INT(0)])
    CallFunction("chr_create", [INT(15000), 'chr0500', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15001), 'chr0501b', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15002), 'chr0502', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15003), 'chr0503a', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15004), 'chr0503b', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15005), 'chr0510', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15006), 'chr0513_c01', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15007), 'chr0520_c01', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15008), 'chr0532a', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15009), 'chr0610', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15010), 'chr0705', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15011), 'chr0715', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15012), 'chr5409', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15013), 'chr5502', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15014), 'chr5503', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15015), 'chr5513_c01', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15016), 'chr5513a', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15017), 'chr5541b', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15018), 'chr5570b', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15019), 'chr5601', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15020), 'chr5670', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15021), 'chr5675a', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15022), 'chr5705a', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [INT(15023), 'chr5735_c01', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("effect_load", [INT(65535), INT(3066), 'event/ev3my04_14_08_25', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3069), 'event/ev3my04_14_08_28', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3065), 'event/ev3my04_14_08_24', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3075), 'battle/scrl01', INT(1)])
    CallFunction("fade_in", [INT(0), INT(0), FLOAT(0.0), INT(0)])

    Label("Loc_33")

    JumpWhenFalse("Loc_34", LoadVar("PARAM_0"))
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_04_14_08_4_16'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv_04_14_08_4_16'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv_04_14_08_4_16'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_04_14_08_4_17'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_04_14_08_4_18'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv_04_14_08_4_18'])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_4_16', 'ev_04_14_08_4_16', INT(4)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_4_17', 'ev_04_14_08_4_17', INT(4)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_08_4_18', 'ev_04_14_08_4_18', INT(4)])
    CallFunction("effect_load", [INT(65535), INT(3063), 'event/ev3my04_14_08_22', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3067), 'event/ev3my04_14_08_26', INT(1)])
    CallFunction("portrait_create", [INT(17), 'vis3_5017', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("end_async", [])

    Label("Loc_34")

    JumpWhenFalse("Loc_35", or2(equal(LoadVar("PARAM_1"), INT(0)), equal(LoadVar("PARAM_0"), INT(1))))
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_35")

    JumpWhenFalse("Loc_36", LoadVar("PARAM_1"))
    CallFunction("SOUND_PLAY_BGM", [INT(1020), INT(2), INT(0), FLOAT(0.0), add(INT(370000), multiply(add(add(FLOAT(63.66749572753906), FLOAT(16.467193603515625)), FLOAT(29.984664916992188)), INT(48000))), INT(0), INT(244)])
    CallFunction("start_timer", [])

    Label("Loc_36")

    CallFunction("portrait_create", [INT(30), 'vis3_5120', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_create", [INT(31), 'vis3_5121', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(1), INT(1), INT(2)])
    CallFunction("portrait_show", [INT(30)])
    CallFunction("chr_set_shadow_dir", [FLOAT(0.5), INT(-1), INT(-1)])
    CallFunction("chr_reset_light_rot", [INT(-1)])
    CallFunction("map_change_env", [INT(7)])
    CallFunction("chr_face", [LoadVar("VAR_2"), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    CallFunction("chr_face", [LoadVar("VAR_3"), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    CallFunction("chr_face", [LoadVar("VAR_4"), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    CallFunction("chr_set_flag", [LoadVar("VAR_2"), or1(INT(8), INT(16))])
    CallFunction("chr_set_flag", [LoadVar("VAR_3"), or1(INT(8), INT(16))])
    CallFunction("chr_set_flag", [LoadVar("VAR_4"), or1(INT(8), INT(16))])
    CallFunction("chr_set_pos", [LoadVar("VAR_5"), FLOAT(0.0), FLOAT(254.333984375), FLOAT(-121.99197387695312), FLOAT(0.0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [FLOAT(1.0), FLOAT(20.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_blur_level", [INT(3), FLOAT(0.0), INT(3)])
    CallFunction("event_maya_scene_attach_camera", ['gameCamera', INT(4), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_2"), 'Game_Point', INT(4)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_3"), 'Game_Point0', INT(4)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_4"), 'Game_Point1', INT(4)])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(0), INT(0), INT(4)])
    CallFunction("get_timer", [])
    AssignVar("VAR_6", LoadResult(0))
    AssignVar("VAR_7", 'カット16_走り出すヴァン ')
    POP2(2)
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(42124), FLOAT(-10.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(0.6659998893737793), INT(1), INT(0), INT(2)])
    CallFunction("MayaEvent04_14_08_4ChrDisp", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4"), INT(1), INT(1), INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3069), INT(568), INT(128), FLOAT(3.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(568), INT(0), FLOAT(5.989999771118164), FLOAT(-119.8499755859375), INT(0), INT(0), INT(0), INT(25), INT(25), INT(25)])
    CallFunction("effect_set_color", [INT(65535), INT(568), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3063), INT(562), INT(128), FLOAT(1.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(562), LoadVar("VAR_2"), INT(0), INT(0), INT(0), INT(0), INT(180), INT(0), INT(10), INT(10), INT(10), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_play", [INT(65535), INT(3075), INT(574), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(574), INT(0), FLOAT(0.19999998807907104), INT(0), INT(0), INT(0), INT(-10), INT(20), FLOAT(1.299999713897705), INT(1)])
    CallFunction("effect_set_color", [INT(65535), INT(574), divide(INT(256), FLOAT(256.0)), divide(INT(256), FLOAT(256.0)), divide(INT(128), FLOAT(256.0)), FLOAT(0.0), INT(0)])
    CallFunction("chr_reset_flag", [INT(15000), INT(2)])
    CallFunction("chr_reset_flag", [INT(15001), INT(2)])
    CallFunction("chr_reset_flag", [INT(15002), INT(2)])
    CallFunction("chr_reset_flag", [INT(15003), INT(2)])
    CallFunction("chr_reset_flag", [INT(15004), INT(2)])
    CallFunction("chr_reset_flag", [INT(15005), INT(2)])
    CallFunction("chr_reset_flag", [INT(15006), INT(2)])
    CallFunction("chr_reset_flag", [INT(15007), INT(2)])
    CallFunction("chr_reset_flag", [INT(15008), INT(2)])
    CallFunction("chr_reset_flag", [INT(15009), INT(2)])
    CallFunction("chr_reset_flag", [INT(15010), INT(2)])
    CallFunction("chr_reset_flag", [INT(15011), INT(2)])
    CallFunction("chr_reset_flag", [INT(15012), INT(2)])
    CallFunction("chr_reset_flag", [INT(15013), INT(2)])
    CallFunction("chr_reset_flag", [INT(15014), INT(2)])
    CallFunction("chr_reset_flag", [INT(15015), INT(2)])
    CallFunction("chr_reset_flag", [INT(15016), INT(2)])
    CallFunction("chr_reset_flag", [INT(15017), INT(2)])
    CallFunction("chr_reset_flag", [INT(15018), INT(2)])
    CallFunction("chr_reset_flag", [INT(15019), INT(2)])
    CallFunction("chr_reset_flag", [INT(15020), INT(2)])
    CallFunction("chr_reset_flag", [INT(15021), INT(2)])
    CallFunction("chr_reset_flag", [INT(15022), INT(2)])
    CallFunction("chr_reset_flag", [INT(15023), INT(2)])
    CallFunction("chr_set_pos", [INT(15000), FLOAT(2.158999443054199), FLOAT(5.996999740600586), FLOAT(345.73193359375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15001), FLOAT(-1.9730000495910645), FLOAT(5.996999740600586), FLOAT(346.0859375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15002), FLOAT(-9.556999206542969), FLOAT(5.996999740600586), FLOAT(342.7340087890625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15003), FLOAT(2.807999610900879), FLOAT(5.996999740600586), FLOAT(337.4239501953125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15004), FLOAT(-1.1770000457763672), FLOAT(5.996999740600586), FLOAT(344.56201171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15005), FLOAT(-15.11199951171875), FLOAT(5.996999740600586), FLOAT(322.8199462890625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15006), FLOAT(-5.647998809814453), FLOAT(5.996999740600586), FLOAT(346.8428955078125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15007), FLOAT(-5.538000106811523), FLOAT(5.996999740600586), FLOAT(330.677001953125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15008), FLOAT(-16.25), FLOAT(5.996999740600586), FLOAT(298.8909912109375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15009), FLOAT(-10.738998413085938), FLOAT(5.996999740600586), FLOAT(327.8699951171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15010), FLOAT(-2.6539993286132812), FLOAT(6.123998641967773), FLOAT(326.2379150390625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15011), FLOAT(-4.930999755859375), FLOAT(5.996999740600586), FLOAT(278.972900390625), FLOAT(125.5)])
    CallFunction("chr_set_pos", [INT(15012), FLOAT(-5.6529998779296875), FLOAT(5.996999740600586), FLOAT(339.3709716796875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15013), FLOAT(-3.293999671936035), FLOAT(5.996999740600586), FLOAT(335.4639892578125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15014), FLOAT(2.3309993743896484), FLOAT(5.996999740600586), FLOAT(331.3590087890625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15015), FLOAT(-6.546998977661133), FLOAT(5.996999740600586), FLOAT(321.9630126953125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15016), FLOAT(-5.701000213623047), FLOAT(5.996999740600586), FLOAT(343.034912109375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15017), FLOAT(-3.177000045776367), FLOAT(5.996999740600586), FLOAT(288.4249267578125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15018), FLOAT(-9.437999725341797), FLOAT(5.996999740600586), FLOAT(319.386962890625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15019), FLOAT(-3.5809993743896484), FLOAT(5.996999740600586), FLOAT(298.6549072265625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15020), FLOAT(-20.51300048828125), FLOAT(5.996999740600586), FLOAT(315.574951171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15021), FLOAT(-9.018997192382812), FLOAT(5.996999740600586), FLOAT(337.3369140625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15022), FLOAT(-2.421999931335449), FLOAT(5.996999740600586), FLOAT(314.7989501953125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15023), FLOAT(-12.289997100830078), FLOAT(5.996999740600586), FLOAT(337.14697265625), FLOAT(180.0)])
    CallFunction("chr_look_chr", [INT(15000), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15001), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15002), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15003), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15004), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15005), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15006), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15007), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15008), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15009), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15010), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15011), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15012), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15013), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15014), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15015), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15016), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15017), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15018), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15019), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15020), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15021), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15022), LoadVar("VAR_5"), INT(0)])
    CallFunction("chr_look_chr", [INT(15023), LoadVar("VAR_5"), INT(0)])
    Command("SetAnimation", [INT(15001), INT(2), 'AniEvHirumiLoop', INT(0)])
    Command("SetAnimation", [INT(15002), INT(2), 'AniEvWait2', INT(0)])
    Command("SetAnimation", [INT(15003), INT(2), 'AniEvOdorokiLoop', INT(0)])
    Command("SetAnimation", [INT(15004), INT(2), 'AniEvKintyoLoop', INT(0)])
    Command("SetAnimation", [INT(15005), INT(2), 'AniEvKintyo2Loop', INT(0)])
    Command("SetAnimation", [INT(15006), INT(2), 'AniEvKintyo3Loop', INT(0)])
    Command("SetAnimation", [INT(15007), INT(2), 'AniEvKatatedakiLoop', INT(0)])
    Command("SetAnimation", [INT(15008), INT(2), 'AniEvTemuneLoop', INT(0)])
    Command("SetAnimation", [INT(15009), INT(2), 'AniEvKintyo2Loop', INT(0)])
    Command("SetAnimation", [INT(15010), INT(2), 'AniEvTekosiLoop', INT(0)])
    Command("SetAnimation", [INT(15011), INT(2), 'AniEvUdegumiLoop', INT(0)])
    Command("SetAnimation", [INT(15012), INT(2), 'AniEvUdegumiF', INT(0)])
    Command("SetAnimation", [INT(15013), INT(2), 'AniEvHirumiLoop', INT(0)])
    Command("SetAnimation", [INT(15014), INT(2), 'AniEvWait2', INT(0)])
    Command("SetAnimation", [INT(15015), INT(2), 'AniEvOdorokiLoop', INT(0)])
    Command("SetAnimation", [INT(15016), INT(2), 'AniEvKintyoLoop', INT(0)])
    Command("SetAnimation", [INT(15017), INT(2), 'AniEvKintyo2Loop', INT(0)])
    Command("SetAnimation", [INT(15018), INT(2), 'AniEvKintyo3Loop', INT(0)])
    Command("SetAnimation", [INT(15019), INT(2), 'AniEvKatatedakiLoop', INT(0)])
    Command("SetAnimation", [INT(15021), INT(2), 'AniEvKintyo3Loop', INT(0)])
    Command("SetAnimation", [INT(15022), INT(2), 'AniEvTekosiLoop', INT(0)])
    Command("SetAnimation", [INT(15023), INT(2), 'AniEvUdegumiLoop', INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_4_16', INT(4)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv_04_14_08_4_16', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv_04_14_08_4_16', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniEv_04_14_08_4_16', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_2"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_3"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_4"), INT(1), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(10), INT(0)])
    CallFunction("portrait_show", [INT(17)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(30), INT(0)])
    Command("Cmd_system_03", [INT(15003), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), add(INT(30), multiply(divide(INT(110), FLOAT(9.0)), INT(1))), INT(0)])
    Command("Cmd_system_03", [INT(15004), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), add(INT(30), multiply(divide(INT(110), FLOAT(9.0)), INT(2))), INT(0)])
    Command("Cmd_system_03", [INT(15021), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), add(INT(30), multiply(divide(INT(110), FLOAT(9.0)), INT(3))), INT(0)])
    Command("Cmd_system_03", [INT(15023), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), add(INT(30), multiply(divide(INT(110), FLOAT(9.0)), INT(4))), INT(0)])
    Command("Cmd_system_03", [INT(15000), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), add(INT(30), multiply(divide(INT(110), FLOAT(9.0)), INT(5))), INT(0)])
    Command("Cmd_system_03", [INT(15001), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), add(INT(30), multiply(divide(INT(110), FLOAT(9.0)), INT(6))), INT(0)])
    Command("Cmd_system_03", [INT(15006), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-18.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), add(INT(30), multiply(divide(INT(110), FLOAT(9.0)), INT(7))), INT(0)])
    Command("Cmd_system_03", [INT(15012), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-18.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_system_03", [INT(65535), INT(246), 'sound.EvFootSE_01', FLOAT(-3.0), FLOAT(0.6999998092651367)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), add(INT(30), multiply(divide(INT(110), FLOAT(9.0)), INT(8))), INT(0)])
    CallFunction("sound_play_voice", [INT(65535), INT(40457), FLOAT(-10.0), FLOAT(-0.19999998807907104), FLOAT(1.0), INT(-1), INT(0)])
    Command("Cmd_system_03", [INT(15016), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), add(INT(30), INT(110)), INT(0)])
    Command("Cmd_system_03", [INT(15002), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-10.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_voice", [INT(65535), INT(40367), FLOAT(-15.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("wait_timer", [subtract(FLOAT(116.17837524414062), multiply(LoadVar("PARAM_1"), add(add(FLOAT(63.66749572753906), FLOAT(16.467193603515625)), FLOAT(29.984664916992188))))])
    CallFunction("portrait_hide", [INT(17)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), add(INT(30), INT(115)), INT(0)])
    CallFunction("portrait_hide", [INT(30)])
    CallFunction("portrait_show", [INT(31)])
    CallFunction("terminate", [INT(15000), INT(0)])
    CallFunction("terminate", [INT(15001), INT(0)])
    CallFunction("terminate", [INT(15002), INT(0)])
    CallFunction("terminate", [INT(15003), INT(0)])
    CallFunction("terminate", [INT(15004), INT(0)])
    CallFunction("terminate", [INT(15006), INT(0)])
    CallFunction("terminate", [INT(15012), INT(0)])
    CallFunction("terminate", [INT(15016), INT(0)])
    CallFunction("terminate", [INT(15021), INT(0)])
    CallFunction("terminate", [INT(15023), INT(0)])
    CallFunction("chr_set_color", [INT(15000), INT(1), INT(1), INT(1), INT(0), INT(3), INT(0)])
    CallFunction("chr_set_color", [INT(15001), INT(1), INT(1), INT(1), INT(0), INT(3), INT(0)])
    CallFunction("chr_set_color", [INT(15002), INT(1), INT(1), INT(1), INT(0), INT(3), INT(0)])
    CallFunction("chr_set_color", [INT(15003), INT(1), INT(1), INT(1), INT(0), INT(3), INT(0)])
    CallFunction("chr_set_color", [INT(15004), INT(1), INT(1), INT(1), INT(0), INT(3), INT(0)])
    CallFunction("chr_set_color", [INT(15006), INT(1), INT(1), INT(1), INT(0), INT(3), INT(0)])
    CallFunction("chr_set_color", [INT(15012), INT(1), INT(1), INT(1), INT(0), INT(3), INT(0)])
    CallFunction("chr_set_color", [INT(15016), INT(1), INT(1), INT(1), INT(0), INT(3), INT(0)])
    CallFunction("chr_set_color", [INT(15021), INT(1), INT(1), INT(1), INT(0), INT(3), INT(0)])
    CallFunction("chr_set_color", [INT(15023), INT(1), INT(1), INT(1), INT(0), INT(3), INT(0)])
    CallFunction("chr_set_alpha", [INT(15000), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(15001), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(15002), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(15003), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(15004), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(15006), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(15012), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(15016), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(15021), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(15023), INT(1), INT(0), INT(0)])
    CallFunction("terminate", [INT(65535), INT(246)])
    CallFunction("get_timer", [])
    AssignVar("VAR_6", LoadResult(0))
    AssignVar("VAR_7", 'カット17_走り続けるヴァン ')
    POP2(2)
    CallFunction("MayaEvent04_14_08_4ChrDisp", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4"), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(15000), FLOAT(-3.5219993591308594), FLOAT(5.996999740600586), FLOAT(349.0458984375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15001), FLOAT(-1.9730000495910645), FLOAT(5.996999740600586), FLOAT(346.0859375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15002), FLOAT(-9.556999206542969), FLOAT(5.996999740600586), FLOAT(342.7340087890625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15003), FLOAT(2.807999610900879), FLOAT(5.996999740600586), FLOAT(337.4239501953125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15004), FLOAT(-10.83199691772461), FLOAT(5.996999740600586), FLOAT(345.1669921875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15005), FLOAT(-15.11199951171875), FLOAT(5.996999740600586), FLOAT(322.8199462890625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15006), FLOAT(-5.647998809814453), FLOAT(5.996999740600586), FLOAT(351.9229736328125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15007), FLOAT(-5.538000106811523), FLOAT(5.996999740600586), FLOAT(330.677001953125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15008), FLOAT(-21.570999145507812), FLOAT(5.996999740600586), FLOAT(344.625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15009), FLOAT(-10.738998413085938), FLOAT(5.996999740600586), FLOAT(327.8699951171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15010), FLOAT(-2.6539993286132812), FLOAT(6.123998641967773), FLOAT(326.2379150390625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15011), FLOAT(-17.203994750976562), FLOAT(5.996999740600586), FLOAT(341.5050048828125), FLOAT(125.5)])
    CallFunction("chr_set_pos", [INT(15012), FLOAT(-5.6529998779296875), FLOAT(5.996999740600586), FLOAT(336.9039306640625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15013), FLOAT(-3.293999671936035), FLOAT(5.996999740600586), FLOAT(335.4639892578125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15014), FLOAT(-18.604995727539062), FLOAT(5.996999740600586), FLOAT(326.98095703125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15015), FLOAT(-6.546998977661133), FLOAT(5.996999740600586), FLOAT(321.9630126953125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15016), FLOAT(-5.701000213623047), FLOAT(5.996999740600586), FLOAT(342.0379638671875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15017), FLOAT(-24.39299774169922), FLOAT(5.996999740600586), FLOAT(329.2579345703125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15018), FLOAT(-9.437999725341797), FLOAT(5.996999740600586), FLOAT(319.386962890625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15019), FLOAT(-17.60399627685547), FLOAT(5.996999740600586), FLOAT(336.1859130859375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15020), FLOAT(-20.51300048828125), FLOAT(5.996999740600586), FLOAT(315.574951171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15021), FLOAT(-9.018997192382812), FLOAT(5.996999740600586), FLOAT(333.2999267578125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15022), FLOAT(-2.421999931335449), FLOAT(5.996999740600586), FLOAT(314.7989501953125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15023), FLOAT(-12.289997100830078), FLOAT(5.996999740600586), FLOAT(337.14697265625), FLOAT(180.0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_4_17', INT(4)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv_04_14_08_4_17', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_2"), INT(1), INT(1)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvFootSE_01', FLOAT(0.0), FLOAT(0.2999999523162842)])
    CallFunction("effect_attach_chr", [INT(65535), INT(562), LoadVar("VAR_2"), INT(0), INT(0), INT(0), INT(0), INT(-90), INT(0), INT(10), INT(10), INT(10), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_set_transform", [INT(65535), INT(574), INT(0), FLOAT(0.19999998807907104), INT(10), INT(0), INT(0), INT(0), INT(20), INT(1), INT(1)])
    CallFunction("effect_set_color", [INT(65535), INT(574), divide(INT(74), FLOAT(256.0)), divide(INT(72), FLOAT(256.0)), divide(INT(22), FLOAT(256.0)), FLOAT(0.0), INT(0)])
    CallFunction("screen_line_blur_attach_chr", [LoadVar("VAR_2"), 'Head', INT(0), INT(0), INT(0), INT(100), INT(10), FLOAT(0.5), FLOAT(0.0), INT(0), INT(0), FLOAT(1.0), FLOAT(10.0), INT(0)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-10.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_system_03", [INT(15001), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(6), INT(0)])
    Command("Cmd_system_03", [INT(15008), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(12), INT(0)])
    Command("Cmd_system_03", [INT(15016), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    Command("Cmd_system_03", [INT(15011), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-18.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(18), INT(0)])
    Command("Cmd_system_03", [INT(15019), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    Command("Cmd_system_03", [INT(15012), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(24), INT(0)])
    Command("Cmd_system_03", [INT(15021), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    Command("Cmd_system_03", [INT(15007), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-16.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(36), INT(0)])
    Command("Cmd_system_03", [INT(15017), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    Command("Cmd_system_03", [INT(15009), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-18.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(62), INT(0)])
    Command("Cmd_system_03", [INT(15023), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-12.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(66), INT(0)])
    Command("Cmd_system_03", [INT(15010), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    Command("Cmd_system_03", [INT(15005), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-14.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(84), INT(0)])
    Command("Cmd_system_03", [INT(15018), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    Command("Cmd_system_03", [INT(15022), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-18.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(90), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(108), INT(0)])
    Command("Cmd_system_03", [INT(15020), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-12.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(120), INT(0)])
    Command("Cmd_system_03", [INT(15015), INT(0), 'MayaEvent04_14_08_4ChrDissapear'])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-20.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42010), FLOAT(-6.0), INT(2), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(135), INT(0)])
    CallFunction("terminate", [INT(65535), INT(245)])
    CallFunction("sound_stop_se", [INT(42124), INT(1)])
    CallFunction("wait_timer", [subtract(FLOAT(121.84625244140625), multiply(LoadVar("PARAM_1"), add(add(FLOAT(63.66749572753906), FLOAT(16.467193603515625)), FLOAT(29.984664916992188))))])
    CallFunction("effect_stop", [INT(65535), INT(574), INT(0), FLOAT(0.0)])
    CallFunction("terminate", [LoadVar("VAR_2"), INT(0)])
    CallFunction("screen_blur_set_default", [INT(0), INT(0)])
    CallFunction("sound_stop_se", [INT(42010), INT(2)])
    CallFunction("get_timer", [])
    AssignVar("VAR_6", LoadResult(0))
    AssignVar("VAR_7", 'カット18_手を伸ばすヴァン ')
    POP2(2)
    CallFunction("MayaEvent04_14_08_4ChrDisp", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4"), INT(1), INT(0), INT(1)])
    CallFunction("chr_set_pos", [INT(15000), FLOAT(-0.5989999771118164), FLOAT(5.996999740600586), FLOAT(353.031982421875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15001), FLOAT(7.640998840332031), FLOAT(5.996999740600586), FLOAT(350.0718994140625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15002), FLOAT(-4.170000076293945), FLOAT(5.996999740600586), FLOAT(335.8319091796875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15003), FLOAT(-12.680999755859375), FLOAT(5.996999740600586), FLOAT(347.06689453125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15004), FLOAT(-6.959999084472656), FLOAT(5.996999740600586), FLOAT(327.0419921875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15005), FLOAT(-5.49799919128418), FLOAT(5.996999740600586), FLOAT(326.805908203125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15006), FLOAT(-4.737998962402344), FLOAT(5.996999740600586), FLOAT(345.5999755859375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15007), FLOAT(4.076000213623047), FLOAT(5.996999740600586), FLOAT(334.6629638671875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15008), FLOAT(13.116996765136719), FLOAT(5.996999740600586), FLOAT(354.138916015625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15009), FLOAT(-1.125), FLOAT(5.996999740600586), FLOAT(331.85595703125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15010), FLOAT(6.959999084472656), FLOAT(6.123998641967773), FLOAT(330.2239990234375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15011), FLOAT(-7.590000152587891), FLOAT(5.996999740600586), FLOAT(345.490966796875), FLOAT(125.5)])
    CallFunction("chr_set_pos", [INT(15012), FLOAT(3.9609994888305664), FLOAT(5.996999740600586), FLOAT(340.8900146484375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15013), FLOAT(6.319999694824219), FLOAT(5.996999740600586), FLOAT(339.449951171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15014), FLOAT(10.006999969482422), FLOAT(5.996999740600586), FLOAT(328.52099609375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15015), FLOAT(3.0669994354248047), FLOAT(5.996999740600586), FLOAT(325.948974609375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15016), FLOAT(3.9130001068115234), FLOAT(5.996999740600586), FLOAT(346.02392578125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15017), FLOAT(13.522998809814453), FLOAT(5.996999740600586), FLOAT(337.89599609375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15018), FLOAT(-1.2489995956420898), FLOAT(5.996999740600586), FLOAT(327.2469482421875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15019), FLOAT(-7.989999771118164), FLOAT(5.996999740600586), FLOAT(340.1719970703125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15020), FLOAT(8.56399917602539), FLOAT(5.996999740600586), FLOAT(339.2489013671875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15021), FLOAT(0.5950000286102295), FLOAT(5.996999740600586), FLOAT(337.2860107421875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15022), FLOAT(5.142999649047852), FLOAT(5.996999740600586), FLOAT(330.5269775390625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(15023), FLOAT(-2.675999641418457), FLOAT(5.996999740600586), FLOAT(341.1329345703125), FLOAT(180.0)])
    CallFunction("effect_attach_chr", [INT(65535), INT(562), LoadVar("VAR_2"), INT(0), INT(0), INT(0), INT(-30), INT(0), INT(0), INT(10), INT(10), INT(10), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_08_4_18', INT(4)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv_04_14_08_4_18', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniEv_04_14_08_4_18', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_2"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_4"), INT(1), INT(1)])
    CallFunction("portrait_hide", [INT(31)])
    CallFunction("sound_play_voice", [INT(65535), INT(40366), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    Command("Cmd_system_03", [LoadVar("VAR_4"), INT(0), 'MayaEvent04_14_08_4ChrDissapear', INT(1)])
    Command("Cmd_system_03", [INT(15002), INT(0), 'MayaEvent04_14_08_4ChrDissapear', INT(4)])
    Command("Cmd_system_03", [INT(15022), INT(0), 'MayaEvent04_14_08_4ChrDissapear', INT(4)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(3), INT(0)])
    Command("Cmd_system_03", [INT(15003), INT(0), 'MayaEvent04_14_08_4ChrDissapear', INT(4)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(6), INT(0)])
    Command("Cmd_system_03", [INT(15004), INT(0), 'MayaEvent04_14_08_4ChrDissapear', INT(4)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(9), INT(0)])
    Command("Cmd_system_03", [INT(15006), INT(0), 'MayaEvent04_14_08_4ChrDissapear', INT(4)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(12), INT(0)])
    Command("Cmd_system_03", [INT(15013), INT(0), 'MayaEvent04_14_08_4ChrDissapear', INT(4)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(14), INT(0)])
    Command("Cmd_system_03", [INT(15014), INT(0), 'MayaEvent04_14_08_4ChrDissapear', INT(4)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(21), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3067), INT(526), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(526), LoadVar("VAR_2"), INT(0), INT(0), FLOAT(0.0007999998051673174), INT(10), INT(-12), INT(0), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), 'Right_eye', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("sound_play_se", [INT(41402), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.5), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(38), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3066), INT(525), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(525), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("event_maya_scene_wait_animeclip", [INT(4)])
    CallFunction("effect_stop", [INT(65535), INT(525), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(528), INT(0), FLOAT(0.0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(1), FLOAT(1.0), INT(2)])
    CallFunction("sound_wait_voice", [INT(65535), INT(40366)])
    CallFunction("wait_timer", [subtract(FLOAT(125.13027954101562), multiply(LoadVar("PARAM_1"), add(add(FLOAT(63.66749572753906), FLOAT(16.467193603515625)), FLOAT(29.984664916992188))))])
    CallFunction("event_maya_scene_release", [INT(4)])
    CallFunction("effect_stop", [INT(65535), INT(562), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(568), INT(0), FLOAT(0.0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_reset_flag", [LoadVar("VAR_3"), or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_reset_flag", [LoadVar("VAR_4"), or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_04_14_08_4_16'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv_04_14_08_4_16'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv_04_14_08_4_16'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_04_14_08_4_17'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_04_14_08_4_18'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv_04_14_08_4_18'])
    CallFunction("chr_face", [LoadVar("VAR_2"), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_face", [LoadVar("VAR_3"), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_face", [LoadVar("VAR_4"), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'DefaultFace', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'DefaultFace', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'DefaultFace', INT(0)])
    CallFunction("portrait_release", [INT(17)])
    CallFunction("portrait_release", [INT(30)])
    CallFunction("portrait_release", [INT(31)])
    CallFunction("screen_dof_set_focus_range", [INT(0), INT(10), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(0)])
    CallFunction("get_timer", [])
    AssignVar("VAR_6", LoadResult(0))
    AssignVar("VAR_7", 'タイマー終了 ')
    POP2(2)
    CallFunction("stop_timer", [])
    JumpWhenFalse("Loc_37", LoadVar("PARAM_1"))
    CallFunction("fade_in", [FLOAT(0.5), INT(1), INT(0), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    CallFunction("chr_release", [LoadVar("VAR_3")])
    CallFunction("chr_release", [LoadVar("VAR_4")])
    CallFunction("chr_release", [LoadVar("VAR_5")])
    CallFunction("chr_release", [INT(15001)])
    CallFunction("chr_release", [INT(15002)])
    CallFunction("chr_release", [INT(15003)])
    CallFunction("chr_release", [INT(15004)])
    CallFunction("chr_release", [INT(15005)])
    CallFunction("chr_release", [INT(15006)])
    CallFunction("chr_release", [INT(15007)])
    CallFunction("chr_release", [INT(15008)])
    CallFunction("chr_release", [INT(15009)])
    CallFunction("chr_release", [INT(15010)])
    CallFunction("chr_release", [INT(15011)])
    CallFunction("chr_release", [INT(15012)])
    CallFunction("chr_release", [INT(15013)])
    CallFunction("chr_release", [INT(15014)])
    CallFunction("chr_release", [INT(15015)])
    CallFunction("chr_release", [INT(15016)])
    CallFunction("chr_release", [INT(15017)])
    CallFunction("chr_release", [INT(15018)])
    CallFunction("chr_release", [INT(15019)])
    CallFunction("chr_release", [INT(15020)])
    CallFunction("chr_release", [INT(15021)])
    CallFunction("chr_release", [INT(15022)])
    CallFunction("chr_release", [INT(15023)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("SelectScene", [INT(3)])

    Label("Loc_37")

    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4149a
    set_current_function("MayaEvent04_14_08_4ChrDisp")
    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions MayaEvent04_14_08_4ChrDisp

    JumpWhenFalse("Loc_38", LoadVar("PARAM_2"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_5"), INT(2)])
    JUMP('Loc_39')

    Label("Loc_38")

    CallFunction("chr_set_flag", [LoadVar("PARAM_5"), INT(2)])

    Label("Loc_39")

    JumpWhenFalse("Loc_40", LoadVar("PARAM_1"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_4"), INT(2)])
    JUMP('Loc_41')

    Label("Loc_40")

    CallFunction("chr_set_flag", [LoadVar("PARAM_4"), INT(2)])

    Label("Loc_41")

    JumpWhenFalse("Loc_42", LoadVar("PARAM_0"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_3"), INT(2)])
    JUMP('Loc_43')

    Label("Loc_42")

    CallFunction("chr_set_flag", [LoadVar("PARAM_3"), INT(2)])

    Label("Loc_43")

    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4156e
    set_current_function("MayaEvent04_14_08_4ChrDissapear")
    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3065), UNDEF(0x0), INT(564), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(564), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions MayaEvent04_14_08_4ChrDissapear

    CallFunction("effect_play", [INT(65535), INT(3065), INT(564), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(564), INT(65534), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("chr_set_color", [INT(65534), INT(5), INT(3), INT(1), divide(FLOAT(0.5), LoadVar("PARAM_0")), INT(3), INT(0)])
    CallFunction("wait", [divide(FLOAT(0.5), LoadVar("PARAM_0"))])
    CallFunction("chr_set_alpha", [INT(65534), FLOAT(0.0), divide(FLOAT(0.2999999523162842), LoadVar("PARAM_0")), INT(0)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x41696
    set_current_function("printCount")
    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions printCount

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_45")

    JumpWhenFalse("Loc_44", INT(1))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    POP2(1)
    CallFunction("wait_f", [INT(1)])
    AssignVar("VAR_1", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    JUMP('Loc_45')

    Label("Loc_44")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x416ef
    set_current_function("SelectScene")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '① Grand Reset Activation, Cut 1-6', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '① Grand Reset Activation, Cut 7-10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '① Grand Reset Activation, Cut 11-15', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '① Grand Reset Activation, Cut 16-18', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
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
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '① Grand Reset Activation, Cut 1-6', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '① Grand Reset Activation, Cut 7-10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '① Grand Reset Activation, Cut 11-15', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '① Grand Reset Activation, Cut 16-18', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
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
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SelectScene

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_51")

    JumpWhenFalse("Loc_46", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), '① Ativação do Grande Reset, Corte 1-6', INT(0)])
    CallFunction("menu_additem", [INT(0), '① Ativação do Grande Reset, Corte 7-10', INT(1)])
    CallFunction("menu_additem", [INT(0), '① Ativação do Grande Reset, Corte 11-15', INT(2)])
    CallFunction("menu_additem", [INT(0), '① Ativação do Grande Reset, Corte 16-18', INT(3)])
    CallFunction("menu_set_cursor_pos", [INT(0), LoadVar("PARAM_0")])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("menu_close", [INT(0)])
    JumpWhenFalse("Loc_47", equal(LoadVar("VAR_1"), INT(0)))
    CallFunction("MayaEvent04_14_08_1", [INT(1), INT(1)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_47")

    JumpWhenFalse("Loc_48", equal(LoadVar("VAR_1"), INT(1)))
    CallFunction("MayaEvent04_14_08_2", [INT(1), INT(1)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_48")

    JumpWhenFalse("Loc_49", equal(LoadVar("VAR_1"), INT(2)))
    CallFunction("MayaEvent04_14_08_3", [INT(1), INT(1)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_49")

    JumpWhenFalse("Loc_50", equal(LoadVar("VAR_1"), INT(3)))
    CallFunction("MayaEvent04_14_08_4", [INT(1), INT(1)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_50")

    JUMP('Loc_51')

    Label("Loc_46")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()