from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "e5100",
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
	name= "CHR_ENABLE",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_ERASE",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_HEAD_NO",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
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
	name= "DOF_ON",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EFFECT_PLAY_ATTACH",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9)],
	output_args = [FLOAT(0.0), '', INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EFFECT_PLAY_CHR",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9)],
	output_args = [FLOAT(0.0), '', INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EFFECT_PLAY_POS",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.0)],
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
	name= "EVENT_NEXT",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_04",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_04_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_04_Genesis_Eff_On",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_04_Monitor_Cam",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_04_Monitor_Eff",
	input_args  = [UNDEF(0x1), UNDEF(0x5)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_04_Monitor_On",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_04_Monitor_Set",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_05",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_05_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_06",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_06_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_07",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_07_END",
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
	name= "PTRT_ERASE",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PTRT_LOAD",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PTRT_SHOW",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(0.0)],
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
	name= "SOUND_PLAY_BGM",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0), INT(244)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "WHITE_FADE_LOAD",
	input_args  = [],
	output_args = [],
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
	name= "camera_vibrate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)],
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
	name= "chr_attach_load_model",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_obj",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_release_obj",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "chr_attach_set_offset",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "chr_detach_obj",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_get_monitor_offscreen_id",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_load_replace_material",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2)],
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
	name= "chr_look_dir",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_move_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "chr_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_animeclip_frame_ratio",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_animeclip_weight",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "chr_set_joint_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "chr_set_look_ik_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_set_replace_material_enable",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_rim_power",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0), INT(0)],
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
	name= "chr_set_specular",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0), INT(0)],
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
	name= "chr_start_eye_dart",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_stop_turn",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_turn_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_unregister_monitor_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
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
	name= "chr_wait_move",
	input_args  = [UNDEF(0x1)],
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
	name= "map_change_env",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_reset_light_color",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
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
	name= "map_set_light_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_shadow_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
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
	name= "mes_close_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(65535)],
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
	name= "mes_set_auto",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_set_chr_text_color_rgb",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "portrait_create",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(-1), INT(-1), INT(-1), INT(0)],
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
	name= "portrait_set_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_set_scale",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "rand",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "terminate",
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
#original file addr: 0x17594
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
#original file addr: 0x175aa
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
#original file addr: 0x175c5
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
#original file addr: 0x175db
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
#original file addr: 0x17605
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
#original file addr: 0x1762a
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
#original file addr: 0x17645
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
#original file addr: 0x17660
    set_current_function("chr_look_dir")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_dir

    Command("Cmd_characters_04", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17685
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
#original file addr: 0x176a5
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
#original file addr: 0x176cf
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
#original file addr: 0x176ea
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
#original file addr: 0x1771e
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
#original file addr: 0x17734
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
#original file addr: 0x1774f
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
#original file addr: 0x1776f
    set_current_function("chr_turn_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_turn_to

    Command("Cmd_characters_0E", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17799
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
#original file addr: 0x177be
    set_current_function("chr_set_specular")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_specular

    Command("Cmd_characters_16", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x177f7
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
#original file addr: 0x17821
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
#original file addr: 0x17841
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
#original file addr: 0x17870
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
#original file addr: 0x1789f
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
#original file addr: 0x178ce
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
#original file addr: 0x178f3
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
#original file addr: 0x17918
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
#original file addr: 0x17933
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
#original file addr: 0x17949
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
#original file addr: 0x1796e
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
#original file addr: 0x17993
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
#original file addr: 0x179a9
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
#original file addr: 0x179b6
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
#original file addr: 0x179d6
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
#original file addr: 0x17a0f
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
#original file addr: 0x17a2a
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
#original file addr: 0x17a4a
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
#original file addr: 0x17a60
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
#original file addr: 0x17a6d
    set_current_function("rand")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions rand

    Command("Cmd_system_13", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17a84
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
#original file addr: 0x17a9a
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
#original file addr: 0x17ac9
    set_current_function("map_set_light_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(55), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_light_color

    Command("Cmd_map_37", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17af8
    set_current_function("map_reset_light_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(56), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_reset_light_color

    Command("Cmd_map_38", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17b18
    set_current_function("map_set_shadow_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(57), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_shadow_color

    Command("Cmd_map_39", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17b42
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
#original file addr: 0x17b5d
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
#original file addr: 0x17b82
    set_current_function("chr_set_animeclip_frame_ratio")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(41), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_frame_ratio

    Command("Cmd_characters_29", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17ba2
    set_current_function("chr_set_animeclip_weight")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(105), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_weight

    Command("Cmd_characters_69", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17bc7
    set_current_function("chr_set_look_ik_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(65), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_look_ik_influence

    Command("Cmd_characters_41", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17be7
    set_current_function("chr_stop_turn")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(69), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_stop_turn

    Command("Cmd_characters_45", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17bfd
    set_current_function("chr_attach_load_model")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(72), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_load_model

    Command("Cmd_characters_48", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17c22
    set_current_function("chr_attach_release_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(73), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_release_obj

    Command("Cmd_characters_49", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17c3d
    set_current_function("chr_attach_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(74), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_obj

    Command("Cmd_characters_4A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17c62
    set_current_function("chr_detach_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(75), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_detach_obj

    Command("Cmd_characters_4B", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17c7d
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
#original file addr: 0x17ca3
    set_current_function("chr_attach_set_offset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(93), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_set_offset

    Command("Cmd_characters_5D", [LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_11", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17ce7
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
#original file addr: 0x17d02
    set_current_function("chr_set_rim_power")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(106), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_rim_power

    Command("Cmd_characters_6A", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17d31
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
#original file addr: 0x17d56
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
#original file addr: 0x17d71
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
#original file addr: 0x17d8c
    set_current_function("chr_set_joint_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(131), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_joint_pos

    Command("Cmd_characters_83", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17dc5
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
#original file addr: 0x17dfe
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
#original file addr: 0x17e37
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
#original file addr: 0x17e66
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
#original file addr: 0x17e86
    set_current_function("chr_load_replace_material")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(172), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_load_replace_material

    Command("Cmd_characters_AC", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17ea6
    set_current_function("chr_set_replace_material_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(174), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_replace_material_enable

    Command("Cmd_characters_AE", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17ec6
    set_current_function("chr_start_eye_dart")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(190), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_start_eye_dart

    Command("Cmd_characters_BE", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17ef0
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
#original file addr: 0x17f1a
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
#original file addr: 0x17f31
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
#original file addr: 0x17f51
    set_current_function("chr_unregister_monitor_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(220), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_unregister_monitor_chr

    Command("Cmd_Auto_Fix_1_220", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17f71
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
#original file addr: 0x17f8c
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
#original file addr: 0x17fc5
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
#original file addr: 0x17ff9
    set_current_function("camera_vibrate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_vibrate

    Command("Cmd_camera_17", [LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_9", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18037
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
#original file addr: 0x18056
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
#original file addr: 0x1806e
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
#original file addr: 0x18092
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
#original file addr: 0x1809f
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
#original file addr: 0x180ac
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
#original file addr: 0x180cc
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
#original file addr: 0x180e2
    set_current_function("mes_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_close_wait

    Command("Cmd_text_09", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x180f8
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
#original file addr: 0x1811d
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
#original file addr: 0x18133
    set_current_function("mes_set_chr_text_color_rgb")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_set_chr_text_color_rgb

    Command("Cmd_text_12", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18158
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
#original file addr: 0x1817d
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
#original file addr: 0x181ac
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
#original file addr: 0x181d1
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
#original file addr: 0x18219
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
#original file addr: 0x18270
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
#original file addr: 0x182c7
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
#original file addr: 0x182fb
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
#original file addr: 0x18325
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
#original file addr: 0x1834f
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
#original file addr: 0x1836a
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
#original file addr: 0x183aa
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
#original file addr: 0x183de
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
#original file addr: 0x183f4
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
#original file addr: 0x18419
    set_current_function("portrait_set_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_pos

    Command("Cmd_portraits_07", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18443
    set_current_function("portrait_set_scale")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_scale

    Command("Cmd_portraits_08", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1846d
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
#original file addr: 0x18483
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
#original file addr: 0x184a3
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
#original file addr: 0x184be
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
#original file addr: 0x184f7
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
#original file addr: 0x1851c
    set_current_function("DOF_ON")
    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 122,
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
#original file addr: 0x185ca
    set_current_function("CHR_HEAD_NO")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'system.FC_Headno', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_HEAD_NO

    Command("Cmd_system_03", [LoadVar("PARAM_4"), INT(0), 'system.FC_Headno', LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18600
    set_current_function("CHR_SHOW")
    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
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
#original file addr: 0x1863f
    set_current_function("CHR_ERASE")
    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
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
#original file addr: 0x1867e
    set_current_function("CHR_ENABLE")
    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions CHR_ENABLE

    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x186bd
    set_current_function("CHR_DISABLE")
    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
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
#original file addr: 0x186fc
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1873e
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_SHOW

    CallFunction("portrait_set_pos", [LoadVar("PARAM_3"), INT(1024), INT(-1), FLOAT(0.0), INT(0)])
    CallFunction("portrait_show", [LoadVar("PARAM_3")])
    CallFunction("portrait_set_alpha", [LoadVar("PARAM_3"), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("portrait_set_alpha", [LoadVar("PARAM_3"), FLOAT(1.0), LoadVar("PARAM_2"), INT(0)])
    CallFunction("portrait_set_scale", [LoadVar("PARAM_3"), LoadVar("PARAM_1"), LoadVar("PARAM_1"), INT(0), INT(0)])
    CallFunction("portrait_set_scale", [LoadVar("PARAM_3"), INT(1), INT(1), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18829
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18859
    set_current_function("WHITE_FADE_LOAD")
    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), 'vis_white', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1920), UNDEF(0x0), INT(1080), UNDEF(0x0)],
    )

#Instructions WHITE_FADE_LOAD

    CallFunction("portrait_create", [INT(31), 'vis_white', INT(0), INT(0), INT(1920), INT(1080), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1889b
    set_current_function("EFFECT_PLAY_ATTACH")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions EFFECT_PLAY_ATTACH

    CallFunction("effect_play", [LoadVar("PARAM_15"), LoadVar("PARAM_14"), LoadVar("PARAM_13"), INT(0), LoadVar("PARAM_2"), INT(-1)])
    CallFunction("effect_attach_chr", [LoadVar("PARAM_15"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_1"), or1(INT(3), INT(256))])
    AssignVar("VAR_16", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18932
    set_current_function("EFFECT_PLAY_CHR")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EFFECT_PLAY_CHR

    CallFunction("effect_play", [LoadVar("PARAM_15"), LoadVar("PARAM_14"), LoadVar("PARAM_13"), INT(0), LoadVar("PARAM_2"), INT(-1)])
    CallFunction("effect_set_transform_chr", [LoadVar("PARAM_15"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_16", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x189c1
    set_current_function("EFFECT_PLAY_POS")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EFFECT_PLAY_POS

    CallFunction("effect_play", [LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), INT(0), LoadVar("PARAM_0"), INT(-1)])
    CallFunction("effect_set_transform", [LoadVar("PARAM_12"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    AssignVar("VAR_13", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18a41
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18a4a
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
#original file addr: 0x18a62
    set_current_function("EV_04_14_04_Monitor_Eff")
#Instructions EV_04_14_04_Monitor_Eff

    AssignVar("VAR_2", INT(518))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JumpWhenFalse("Loc_2", equal(LoadVar("PARAM_1"), INT(40809)))
    AssignVar("VAR_2", INT(518))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_2")

    JumpWhenFalse("Loc_4", equal(LoadVar("PARAM_1"), INT(40810)))
    AssignVar("VAR_2", INT(519))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_4")

    JumpWhenFalse("Loc_5", equal(LoadVar("PARAM_1"), INT(40811)))
    AssignVar("VAR_2", INT(520))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_5")

    JumpWhenFalse("Loc_6", equal(LoadVar("PARAM_1"), INT(40812)))
    AssignVar("VAR_2", INT(521))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_6")

    JumpWhenFalse("Loc_7", equal(LoadVar("PARAM_1"), INT(40813)))
    AssignVar("VAR_2", INT(522))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_7")

    JumpWhenFalse("Loc_8", equal(LoadVar("PARAM_1"), INT(40814)))
    AssignVar("VAR_2", INT(523))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_8")

    JumpWhenFalse("Loc_9", equal(LoadVar("PARAM_1"), INT(40815)))
    AssignVar("VAR_2", INT(524))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("PARAM_1"), INT(40816)))
    AssignVar("VAR_2", INT(525))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_10")

    JumpWhenFalse("Loc_11", equal(LoadVar("PARAM_1"), INT(40817)))
    AssignVar("VAR_2", INT(526))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_11")

    JumpWhenFalse("Loc_12", equal(LoadVar("PARAM_1"), INT(40818)))
    AssignVar("VAR_2", INT(527))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_12")

    JumpWhenFalse("Loc_13", equal(LoadVar("PARAM_1"), INT(40819)))
    AssignVar("VAR_2", INT(528))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_13")

    JumpWhenFalse("Loc_14", equal(LoadVar("PARAM_1"), INT(40820)))
    AssignVar("VAR_2", INT(529))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_14")

    JumpWhenFalse("Loc_15", equal(LoadVar("PARAM_1"), INT(40821)))
    AssignVar("VAR_2", INT(530))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_15")

    JumpWhenFalse("Loc_16", equal(LoadVar("PARAM_1"), INT(40822)))
    AssignVar("VAR_2", INT(531))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_16")

    JumpWhenFalse("Loc_17", equal(LoadVar("PARAM_1"), INT(40823)))
    AssignVar("VAR_2", INT(532))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_17")

    JumpWhenFalse("Loc_18", equal(LoadVar("PARAM_1"), INT(40824)))
    AssignVar("VAR_2", INT(533))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_18")

    JumpWhenFalse("Loc_19", equal(LoadVar("PARAM_1"), INT(40825)))
    AssignVar("VAR_2", INT(534))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_19")

    JumpWhenFalse("Loc_20", equal(LoadVar("PARAM_1"), INT(40832)))
    AssignVar("VAR_2", INT(535))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_20")

    JumpWhenFalse("Loc_21", equal(LoadVar("PARAM_1"), INT(40833)))
    AssignVar("VAR_2", INT(536))
    WriteAtIndex("VAR_2", index="PARAM_0")
    JUMP('Loc_3')

    Label("Loc_21")

    JumpWhenFalse("Loc_3", equal(LoadVar("PARAM_1"), INT(40834)))
    AssignVar("VAR_2", INT(537))
    WriteAtIndex("VAR_2", index="PARAM_0")

    Label("Loc_3")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18d07
    set_current_function("EV_04_14_04_Monitor_Set")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3018), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'M_monitor', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(-0.009109999984502792), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.21039998531341553), UNDEF(0x0), FLOAT(180.78466796875), UNDEF(0x0), FLOAT(0.7103898525238037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.889319896697998), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.619937896728516), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EV_04_14_04_Monitor_Set

    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(518))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("EV_04_14_04_Monitor_Eff", [LoadVar("PARAM_2"), LoadInt(-12)])
    CallFunction("effect_play", [INT(65535), INT(3018), LoadVar("VAR_3"), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), LoadVar("VAR_3"), LoadVar("PARAM_2"), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'world', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("chr_set_monitor", [LoadVar("PARAM_2"), 'M_monitor', INT(0), INT(1), INT(0)])
    CallFunction("chr_register_monitor_chr", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), INT(0)])
    AssignVar("VAR_4", UNDEF(0x0))
    CallFunction("chr_get_monitor_offscreen_id", [LoadVar("PARAM_2"), INT(0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("camera_lookat_chr2", [LoadVar("PARAM_1"), 'Head', FLOAT(-0.009109999984502792), FLOAT(0.0299999937415123), FLOAT(-0.0), FLOAT(0.0), INT(3), LoadVar("VAR_4")])
    CallFunction("camera_rotate_chr", [LoadVar("PARAM_1"), FLOAT(0.21039998531341553), FLOAT(180.78466796875), FLOAT(0.7103898525238037), FLOAT(0.0), INT(3), LoadVar("VAR_4")])
    CallFunction("camera_distance", [FLOAT(1.889319896697998), FLOAT(0.0), INT(3), LoadVar("VAR_4")])
    CallFunction("camera_fov", [FLOAT(15.619937896728516), FLOAT(0.0), INT(3), LoadVar("VAR_4")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18f0f
    set_current_function("EV_04_14_04_Monitor_Cam")
    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(-0.009109999984502792), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.21039998531341553), UNDEF(0x0), FLOAT(180.78466796875), UNDEF(0x0), FLOAT(0.7103898525238037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.889319896697998), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.619937896728516), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EV_04_14_04_Monitor_Cam

    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("chr_get_monitor_offscreen_id", [LoadVar("PARAM_2"), INT(0)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("camera_lookat_chr2", [LoadVar("PARAM_1"), 'Head', FLOAT(-0.009109999984502792), FLOAT(0.0299999937415123), FLOAT(-0.0), FLOAT(0.0), INT(3), LoadVar("VAR_3")])
    CallFunction("camera_rotate_chr", [LoadVar("PARAM_1"), FLOAT(0.21039998531341553), FLOAT(180.78466796875), FLOAT(0.7103898525238037), FLOAT(0.0), INT(3), LoadVar("VAR_3")])
    CallFunction("camera_distance", [FLOAT(1.889319896697998), FLOAT(0.0), INT(3), LoadVar("VAR_3")])
    CallFunction("camera_fov", [FLOAT(15.619937896728516), FLOAT(0.0), INT(3), LoadVar("VAR_3")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x19001
    set_current_function("EV_04_14_04_Monitor_On")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3018), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

#Instructions EV_04_14_04_Monitor_On

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(518))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("EV_04_14_04_Monitor_Eff", [LoadVar("PARAM_1"), LoadInt(-12)])
    JumpWhenFalse("Loc_22", LoadVar("PARAM_0"))
    CallFunction("chr_set_alpha", [LoadVar("PARAM_1"), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3018), LoadVar("VAR_2"), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), LoadVar("VAR_2"), LoadVar("PARAM_1"), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'world', or1(or1(INT(3), INT(256)), INT(1024))])
    JUMP('Loc_23')

    Label("Loc_22")

    CallFunction("chr_set_alpha", [LoadVar("PARAM_1"), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), LoadVar("VAR_2"), INT(0), FLOAT(0.0)])

    Label("Loc_23")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x19158
    set_current_function("EV_04_14_04_Genesis_Eff_On")
    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(504), UNDEF(0x0), INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), INT(505), UNDEF(0x0), INT(40602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(506), UNDEF(0x0), INT(40603), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(507), UNDEF(0x0), INT(40604), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3015), UNDEF(0x0), INT(508), UNDEF(0x0), INT(40605), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3016), UNDEF(0x0), INT(509), UNDEF(0x0), INT(40606), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3017), UNDEF(0x0), INT(510), UNDEF(0x0), INT(40607), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), INT(511), UNDEF(0x0), INT(40608), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions EV_04_14_04_Genesis_Eff_On

    JumpWhenFalse("Loc_24", LoadVar("PARAM_0"))
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3011), INT(504), INT(40601), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(1.0), 'Up_Point', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3012), INT(505), INT(40602), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(1.0), 'Up_Point', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3013), INT(506), INT(40603), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(1.0), 'Up_Point', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3014), INT(507), INT(40604), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(1.0), 'Up_Point', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3015), INT(508), INT(40605), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(1.0), 'Up_Point', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3016), INT(509), INT(40606), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(1.0), 'Up_Point', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3017), INT(510), INT(40607), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(1.0), 'Up_Point', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3012), INT(511), INT(40608), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(1.0), 'Up_Point', INT(3)])
    CallFunction("effect_set_color", [INT(65535), INT(511), FLOAT(0.6999998092651367), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), FLOAT(0.2999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), FLOAT(0.2999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), FLOAT(0.2999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), FLOAT(0.2999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(508), FLOAT(0.2999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(509), FLOAT(0.2999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(510), FLOAT(0.2999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(511), FLOAT(0.5), FLOAT(0.0), INT(0)])
    JUMP('Loc_25')

    Label("Loc_24")

    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(505), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(506), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(507), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(508), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(509), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(510), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(511), INT(0), FLOAT(0.0)])

    Label("Loc_25")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x197c3
    set_current_function("EV_04_14_04")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(1071), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.702999114990234), UNDEF(0x0), FLOAT(1.4519996643066406), UNDEF(0x0), FLOAT(6.342998504638672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.039997100830078), UNDEF(0x0), FLOAT(62.75999450683594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9419994354248047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_4_13', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evcetc_022', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), 'event/evcetc_048', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), 'event/ev3final__071', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), 'event/ev3vis_21', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), 'event/evmd40_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), 'event/evmd40_00b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), 'event/evmd40_00c', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), 'event/evmd40_00d', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3015), UNDEF(0x0), 'event/evmd40_00e', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3016), UNDEF(0x0), 'event/evmd40_00f', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3017), UNDEF(0x0), 'event/evmd40_00g', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3018), UNDEF(0x0), 'event/ev3etc_04b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3019), UNDEF(0x0), 'event/ev3my02C_28_00_01a', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3021), UNDEF(0x0), 'event/ev3final__071b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3022), UNDEF(0x0), 'event/ev3final__071c', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3023), UNDEF(0x0), 'event/evcetc_041', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3024), UNDEF(0x0), 'event/ev3my04_14_08_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'equ0301', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'equ0301_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), 'equ0301_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40822), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40823), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40824), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40825), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40833), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40841), UNDEF(0x0), 'g00dor03', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40822), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40823), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40824), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40825), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40833), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40841), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), 'chr5315_c15', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), 'chr0305_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(10), UNDEF(0x0), 'fc_chr5311_00', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(10), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(129), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMaeLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(503), UNDEF(0x0), INT(140), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(504), UNDEF(0x0), INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), INT(505), UNDEF(0x0), INT(40602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(506), UNDEF(0x0), INT(40603), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(507), UNDEF(0x0), INT(40604), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3015), UNDEF(0x0), INT(508), UNDEF(0x0), INT(40605), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3016), UNDEF(0x0), INT(509), UNDEF(0x0), INT(40606), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3017), UNDEF(0x0), INT(510), UNDEF(0x0), INT(40607), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), INT(511), UNDEF(0x0), INT(40608), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40822), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40823), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40824), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40825), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40833), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40822), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40823), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40824), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40825), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40833), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40822), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40823), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40824), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40825), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40833), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(125), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(105), UNDEF(0x0), FLOAT(1.6719398498535156), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[1]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L_7#G[4]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[1]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#L_7#G[4]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#L_7#G[4]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#L_0#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[4]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#L_0#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv09161Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(150), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), '', UNDEF(0x0), INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), '', UNDEF(0x0), INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), '', UNDEF(0x0), INT(40603), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), '', UNDEF(0x0), INT(40604), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), '', UNDEF(0x0), INT(40605), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), '', UNDEF(0x0), INT(40606), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), '', UNDEF(0x0), INT(40607), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), '', UNDEF(0x0), INT(40608), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-45), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(45), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-135), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(135), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), INT(5), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), 'ef_obj_b028', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), 'Face_Root', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0029999995604157448), UNDEF(0x0), FLOAT(-0.0014999997802078724), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0), FLOAT(0.0002999999560415745), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.15999996662139893), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo3Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(12.444999694824219), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.220998764038086), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(12.930000305175781), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.3559999465942383), UNDEF(0x0), FLOAT(352.8359375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), FLOAT(11.35799789428711), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.6059999465942383), UNDEF(0x0), FLOAT(12.423999786376953), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(9.930000305175781), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.767999649047852), UNDEF(0x0), FLOAT(80.33798217773438), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), FLOAT(9.106998443603516), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(8.454998016357422), UNDEF(0x0), FLOAT(126.4119873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), FLOAT(11.34000015258789), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(7.995998382568359), UNDEF(0x0), FLOAT(146.21795654296875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(8.458000183105469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.26200008392334), UNDEF(0x0), FLOAT(45.06599426269531), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), FLOAT(9.277999877929688), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.811999797821045), UNDEF(0x0), FLOAT(36.17498779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), FLOAT(11.830997467041016), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6679999828338623), UNDEF(0x0), FLOAT(6.5019989013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(3.4709997177124023), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.012998580932617), UNDEF(0x0), FLOAT(310.083984375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(6.092998504638672), UNDEF(0x0), FLOAT(1.109999656677246), UNDEF(0x0), FLOAT(5.341999053955078), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(8.08599853515625), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(0.5289998054504395), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(6.73699951171875), UNDEF(0x0), FLOAT(1.119999885559082), UNDEF(0x0), FLOAT(-4.5019989013671875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(85.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(125.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(12.753997802734375), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(6.368999481201172), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), FLOAT(14.308998107910156), UNDEF(0x0), FLOAT(2.673999786376953), UNDEF(0x0), FLOAT(7.142999649047852), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), FLOAT(14.493999481201172), UNDEF(0x0), FLOAT(2.7729997634887695), UNDEF(0x0), FLOAT(6.7389984130859375), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), FLOAT(13.876998901367188), UNDEF(0x0), FLOAT(2.5109996795654297), UNDEF(0x0), FLOAT(7.906000137329102), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), FLOAT(13.841999053955078), UNDEF(0x0), FLOAT(2.817999839782715), UNDEF(0x0), FLOAT(7.944999694824219), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), FLOAT(14.527000427246094), UNDEF(0x0), FLOAT(2.446000099182129), UNDEF(0x0), FLOAT(6.678998947143555), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), FLOAT(14.053997039794922), UNDEF(0x0), FLOAT(2.5739994049072266), UNDEF(0x0), FLOAT(7.58799934387207), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), FLOAT(14.703998565673828), UNDEF(0x0), FLOAT(2.670999526977539), UNDEF(0x0), FLOAT(6.306999206542969), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), FLOAT(14.64699935913086), UNDEF(0x0), FLOAT(3.0380001068115234), UNDEF(0x0), FLOAT(6.451999664306641), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0), FLOAT(14.062000274658203), UNDEF(0x0), FLOAT(2.88700008392334), UNDEF(0x0), FLOAT(7.559000015258789), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), FLOAT(14.118999481201172), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0), FLOAT(7.455999374389648), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), FLOAT(14.747997283935547), UNDEF(0x0), FLOAT(2.304999351501465), UNDEF(0x0), FLOAT(6.260000228881836), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), FLOAT(13.747997283935547), UNDEF(0x0), FLOAT(2.6359996795654297), UNDEF(0x0), FLOAT(8.254997253417969), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), FLOAT(14.09000015258789), UNDEF(0x0), FLOAT(1.940000057220459), UNDEF(0x0), FLOAT(7.487998962402344), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40822), UNDEF(0x0), FLOAT(13.837997436523438), UNDEF(0x0), FLOAT(2.09999942779541), UNDEF(0x0), FLOAT(7.947999954223633), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40823), UNDEF(0x0), FLOAT(13.82699966430664), UNDEF(0x0), FLOAT(1.8020000457763672), UNDEF(0x0), FLOAT(7.910999298095703), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40824), UNDEF(0x0), FLOAT(13.578998565673828), UNDEF(0x0), FLOAT(1.9869999885559082), UNDEF(0x0), FLOAT(8.40999984741211), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40825), UNDEF(0x0), FLOAT(13.595996856689453), UNDEF(0x0), FLOAT(1.686999797821045), UNDEF(0x0), FLOAT(8.338996887207031), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), FLOAT(14.483997344970703), UNDEF(0x0), FLOAT(2.102999687194824), UNDEF(0x0), FLOAT(6.705999374389648), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40833), UNDEF(0x0), FLOAT(14.55099868774414), UNDEF(0x0), FLOAT(1.7690000534057617), UNDEF(0x0), FLOAT(6.556999206542969), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), FLOAT(14.725997924804688), UNDEF(0x0), FLOAT(2.0369997024536133), UNDEF(0x0), FLOAT(6.2519989013671875), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40841), UNDEF(0x0), FLOAT(3.2079992294311523), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(5.631999969482422), UNDEF(0x0), INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.753000020980835), UNDEF(0x0), FLOAT(0.753000020980835), UNDEF(0x0), FLOAT(0.753000020980835), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), INT(512), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), INT(513), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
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
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.70199966430664), UNDEF(0x0), FLOAT(1.4239997863769531), UNDEF(0x0), FLOAT(6.344999313354492), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.246997833251953), UNDEF(0x0), FLOAT(62.78599548339844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7819995880126953), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(12.753997802734375), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(6.368999481201172), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(42006), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(42011), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(42151), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41177), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.416999816894531), UNDEF(0x0), FLOAT(1.3799996376037598), UNDEF(0x0), FLOAT(6.184000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.253997802734375), UNDEF(0x0), FLOAT(1.419999599456787), UNDEF(0x0), FLOAT(6.9889984130859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.437000274658203), UNDEF(0x0), FLOAT(1.3889999389648438), UNDEF(0x0), FLOAT(6.188999176025391), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.2239990234375), UNDEF(0x0), FLOAT(1.4229998588562012), UNDEF(0x0), FLOAT(7.054998397827148), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(105), UNDEF(0x0), '<#L_7#G[6]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40314), UNDEF(0x0), '<S5><C1>Stop this, Agnès!', UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#L[#60s0]#G[#60s2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(40809), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.404998779296875), UNDEF(0x0), FLOAT(2.4469995498657227), UNDEF(0x0), FLOAT(7.0279998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-25.625999450683594), UNDEF(0x0), FLOAT(72.8079833984375), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2760000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.34000015258789), UNDEF(0x0), FLOAT(2.5109996795654297), UNDEF(0x0), FLOAT(7.125999450683594), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.945999145507812), UNDEF(0x0), FLOAT(71.3280029296875), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1449995040893555), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41521), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(40809), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), INT(40809), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(40809), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), INT(40809), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(40809), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(40809), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), INT(40809), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), INT(40809), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv09162', UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(222), UNDEF(0x0), INT(255), UNDEF(0x0), INT(252), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40315), UNDEF(0x0), 'Dad...', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'Kincaid', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(9), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40316), UNDEF(0x0), 'Locating us posed little issue, I trust.', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.337997436523438), UNDEF(0x0), FLOAT(2.5749998092651367), UNDEF(0x0), FLOAT(7.1529998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.635997772216797), UNDEF(0x0), FLOAT(78.51397705078125), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6539993286132812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.32699966430664), UNDEF(0x0), FLOAT(2.589999198913574), UNDEF(0x0), FLOAT(7.166999816894531), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.70599365234375), UNDEF(0x0), FLOAT(75.36798095703125), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3219995498657227), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(5205), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(105), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEvKaiwaSimple', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(105), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40317), UNDEF(0x0), '<C1>How many times do I have to tell you?!', UNDEF(0x0), INT(10), UNDEF(0x0), "You don't need to bear this burden!", UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(105), UNDEF(0x0), '<#L[#70s1#230w7]#G[4]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40318), UNDEF(0x0), '<C1>Think of when your mother did... Are you really', UNDEF(0x0), INT(10), UNDEF(0x0), 'going to go down the same path as her?!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.435997009277344), UNDEF(0x0), FLOAT(1.3829998970031738), UNDEF(0x0), FLOAT(6.18699836730957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.77399444580078), UNDEF(0x0), FLOAT(-154.6319580078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8529999256134033), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.454998016357422), UNDEF(0x0), FLOAT(1.3989996910095215), UNDEF(0x0), FLOAT(6.21299934387207), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.527999877929688), UNDEF(0x0), FLOAT(-148.572998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9659998416900635), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(12.993000030517578), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(6.490999221801758), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.8499999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[#60s9]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40319), UNDEF(0x0), "It isn't the same at all, so don't fret.", UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[#60sQ]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40320), UNDEF(0x0), "Of course, I'm only ever making you fret... But please,", UNDEF(0x0), INT(10), UNDEF(0x0), 'let me shoulder just a bit of the weight.', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.395000457763672), UNDEF(0x0), FLOAT(2.4019994735717773), UNDEF(0x0), FLOAT(6.931999206542969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-26.02599334716797), UNDEF(0x0), FLOAT(77.20797729492188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.684000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.409000396728516), UNDEF(0x0), FLOAT(2.4629993438720703), UNDEF(0x0), FLOAT(7.021999359130859), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-26.545997619628906), UNDEF(0x0), FLOAT(76.76797485351562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6419992446899414), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(12.753997802734375), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(6.368999481201172), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0), '#L_7#G[4]#M[#30s2+3]#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_7#G[3]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40321), UNDEF(0x0), "<S5><C1>Hey! What's the big idea here?!", UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.6219396591186523), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(1.3719396591186523), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(1.5719399452209473), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(1.471940040588379), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(1.471940040588379), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(1.471940040588379), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.6919398307800293), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(1.5019397735595703), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(1.471940040588379), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(12), UNDEF(0x0), FLOAT(1.4819397926330566), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(149), UNDEF(0x0), FLOAT(1.6719398498535156), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.237998962402344), UNDEF(0x0), FLOAT(2.5639991760253906), UNDEF(0x0), FLOAT(7.217998504638672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.21500015258789), UNDEF(0x0), FLOAT(1.6719999313354492), UNDEF(0x0), FLOAT(7.399999618530273), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.243000030517578), UNDEF(0x0), FLOAT(2.5179996490478516), UNDEF(0x0), FLOAT(7.468999862670898), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(12.87099838256836), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(6.428998947143555), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41521), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41521), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41521), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41521), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40322), UNDEF(0x0), 'Van... Feri... Everyone...', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.914997100830078), UNDEF(0x0), FLOAT(2.4860000610351562), UNDEF(0x0), FLOAT(7.952999114990234), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.094993591308594), UNDEF(0x0), FLOAT(82.38400268554688), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1409997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.926998138427734), UNDEF(0x0), FLOAT(2.469999313354492), UNDEF(0x0), FLOAT(7.9029998779296875), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.055000305175781), UNDEF(0x0), FLOAT(88.50399780273438), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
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
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L[1#100w7]#G[4]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40323), UNDEF(0x0), "<C1>Agnès, no! Whatever you're about to do,", UNDEF(0x0), INT(10), UNDEF(0x0), "I'm against it all the way!", UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.884998321533203), UNDEF(0x0), FLOAT(2.783999443054199), UNDEF(0x0), FLOAT(7.993999481201172), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.944999694824219), UNDEF(0x0), FLOAT(39.10398864746094), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9249999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.861000061035156), UNDEF(0x0), FLOAT(2.7869997024536133), UNDEF(0x0), FLOAT(7.9739990234375), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.384998321533203), UNDEF(0x0), FLOAT(45.66400146484375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo3Teburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_7#G[3]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40324), UNDEF(0x0), '<C1>You lovestruck dumbass! One rejection, and this is', UNDEF(0x0), INT(10), UNDEF(0x0), 'how you take it?!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_7#G[6]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40325), UNDEF(0x0), '<C1>Just double down on seducing the old fart every day', UNDEF(0x0), INT(10), UNDEF(0x0), 'till you finally win him over!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.70199966430664), UNDEF(0x0), FLOAT(2.6619997024536133), UNDEF(0x0), FLOAT(6.323999404907227), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.704999923706055), UNDEF(0x0), FLOAT(89.78399658203125), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.061999797821045), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.722999572753906), UNDEF(0x0), FLOAT(2.6409997940063477), UNDEF(0x0), FLOAT(6.290998458862305), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.98499870300293), UNDEF(0x0), FLOAT(86.42398071289062), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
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
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L[17#220w110]#G[4#220w6]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40326), UNDEF(0x0), "<C1>You're seriously going there?! It's true, though,", UNDEF(0x0), INT(10), UNDEF(0x0), "Agnès. Like it or not, he can't brush you off forever!", UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40327), UNDEF(0x0), '<C1>And also! What the heck are YOU doing here,', UNDEF(0x0), INT(10), UNDEF(0x0), 'Nina?!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.538997650146484), UNDEF(0x0), FLOAT(2.4130001068115234), UNDEF(0x0), FLOAT(6.694999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.784999847412109), UNDEF(0x0), FLOAT(43.78399658203125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.169999599456787), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.2649993896484375), UNDEF(0x0), FLOAT(48.30400085449219), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40328), UNDEF(0x0), '<C1>More to the point... As coworkers and comrades, we', UNDEF(0x0), INT(10), UNDEF(0x0), 'cannot simply cast you aside!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.074996948242188), UNDEF(0x0), FLOAT(2.5269994735717773), UNDEF(0x0), FLOAT(7.559000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.185999870300293), UNDEF(0x0), FLOAT(75.42398071289062), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.867999792098999), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.062999725341797), UNDEF(0x0), FLOAT(2.5349998474121094), UNDEF(0x0), FLOAT(7.597999572753906), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2669999599456787), UNDEF(0x0), FLOAT(69.260986328125), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1609997749328613), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40446), UNDEF(0x0), "<C1>That's right! You comforted me during my own", UNDEF(0x0), INT(10), UNDEF(0x0), 'similar struggles, remember?!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L_7#G[6]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40329), UNDEF(0x0), '<C1>And Gran! Just what are you trying to accomplish', UNDEF(0x0), INT(10), UNDEF(0x0), 'here?!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.64999771118164), UNDEF(0x0), FLOAT(3.0380001068115234), UNDEF(0x0), FLOAT(6.465999603271484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.013999938964844), UNDEF(0x0), FLOAT(41.02398681640625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8799998760223389), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.654998779296875), UNDEF(0x0), FLOAT(3.0009994506835938), UNDEF(0x0), FLOAT(6.434000015258789), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.72899627685547), UNDEF(0x0), FLOAT(43.52699279785156), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.055999755859375), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40330), UNDEF(0x0), "<C1>Even if it's for the sake of humanity's future,", UNDEF(0x0), INT(10), UNDEF(0x0), 'will you truly impose this in full on one girl?!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.902000427246094), UNDEF(0x0), FLOAT(1.5190000534057617), UNDEF(0x0), FLOAT(5.790998458862305), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.55099868774414), UNDEF(0x0), FLOAT(-87.62899780273438), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6979999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.906997680664062), UNDEF(0x0), FLOAT(1.495999813079834), UNDEF(0x0), FLOAT(5.804998397827148), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.750999450683594), UNDEF(0x0), FLOAT(-86.90899658203125), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8829998970031738), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(-5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(140), UNDEF(0x0), '<#L[#30s1]#G[#30s445]#g[#30s445]#M[#30s2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40331), UNDEF(0x0), '<C1>...', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.409000396728516), UNDEF(0x0), FLOAT(1.434000015258789), UNDEF(0x0), FLOAT(1.6329998970031738), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.625999450683594), UNDEF(0x0), FLOAT(178.4239501953125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8899998664855957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.375999450683594), UNDEF(0x0), FLOAT(1.4069995880126953), UNDEF(0x0), FLOAT(1.5980000495910645), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.265998840332031), UNDEF(0x0), FLOAT(179.38397216796875), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0419998168945312), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), 'Maiden in White', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(129), UNDEF(0x0), '<#E[9]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40332), UNDEF(0x0), "It's a shame, Judith... I really did hope to tell you", UNDEF(0x0), INT(10), UNDEF(0x0), 'properly.', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), FLOAT(14.841999053955078), UNDEF(0x0), FLOAT(1.747999668121338), UNDEF(0x0), FLOAT(5.98699951171875), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), FLOAT(14.953998565673828), UNDEF(0x0), FLOAT(2.0239992141723633), UNDEF(0x0), FLOAT(5.812999725341797), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(1.53193998336792), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40822), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(1.4319396018981934), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40823), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(1.3019399642944336), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40824), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(1.6219396591186523), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40825), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(1.6219396591186523), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), INT(169), UNDEF(0x0), FLOAT(1.3719396591186523), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40833), UNDEF(0x0), INT(63), UNDEF(0x0), FLOAT(1.471940040588379), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), INT(21), UNDEF(0x0), FLOAT(1.391939640045166), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.289997100830078), UNDEF(0x0), FLOAT(1.9039998054504395), UNDEF(0x0), FLOAT(7.112998962402344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.30999755859375), UNDEF(0x0), FLOAT(85.50497436523438), UNDEF(0x0), FLOAT(0.7099997997283936), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.771999359130859), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.619998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.268997192382812), UNDEF(0x0), FLOAT(1.9059996604919434), UNDEF(0x0), FLOAT(7.33799934387207), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.509994506835938), UNDEF(0x0), FLOAT(82.50497436523438), UNDEF(0x0), FLOAT(0.7099997997283936), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.5719399452209473), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(1.651939868927002), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41521), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40822), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40823), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40824), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40825), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41521), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40833), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40333), UNDEF(0x0), '<C1>I managed to patch the others in! Agnès!', UNDEF(0x0), INT(10), UNDEF(0x0), 'You need to think this over!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40334), UNDEF(0x0), "<C1>Yeah, seriously, Aggie! Anyone can tell you're about", UNDEF(0x0), INT(10), UNDEF(0x0), 'to do something crazy!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.976997375488281), UNDEF(0x0), FLOAT(1.8550000190734863), UNDEF(0x0), FLOAT(7.72599983215332), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.80999755859375), UNDEF(0x0), FLOAT(27.344993591308594), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3909997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.030998229980469), UNDEF(0x0), FLOAT(1.8919997215270996), UNDEF(0x0), FLOAT(7.663999557495117), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.289997100830078), UNDEF(0x0), FLOAT(31.50499725341797), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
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
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40824), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40833), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40335), UNDEF(0x0), '<C1>Does it involve changing your entire being?!', UNDEF(0x0), INT(10), UNDEF(0x0), 'Like when I was turned into Carmine Altera?!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40336), UNDEF(0x0), "<C1>Except in this case, it'd be irreversible, wouldn't it?!", UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.522998809814453), UNDEF(0x0), FLOAT(2.0819997787475586), UNDEF(0x0), FLOAT(6.681999206542969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.189998626708984), UNDEF(0x0), FLOAT(100.864990234375), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9199998378753662), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.530998229980469), UNDEF(0x0), FLOAT(2.071000099182129), UNDEF(0x0), FLOAT(6.709999084472656), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.14999771118164), UNDEF(0x0), FLOAT(92.26498413085938), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0729999542236328), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40822), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40823), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40825), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#L_7#G[7#50w4]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40337), UNDEF(0x0), '<C1>Please reconsider, Agnès! There must be another', UNDEF(0x0), INT(10), UNDEF(0x0), 'way... There has to be!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.073997497558594), UNDEF(0x0), FLOAT(2.868999481201172), UNDEF(0x0), FLOAT(7.592998504638672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.729999542236328), UNDEF(0x0), FLOAT(44.50498962402344), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8519999980926514), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.073997497558594), UNDEF(0x0), FLOAT(2.86199951171875), UNDEF(0x0), FLOAT(7.566999435424805), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.369998931884766), UNDEF(0x0), FLOAT(52.22499084472656), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0309996604919434), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[Q]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#L_7#G[6]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40338), UNDEF(0x0), "<C1>This isn't like you, Agnès! Think about all the", UNDEF(0x0), INT(10), UNDEF(0x0), "hardships you've overcome with them up till now!", UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.764999389648438), UNDEF(0x0), FLOAT(2.300999641418457), UNDEF(0x0), FLOAT(6.275999069213867), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.269998550415039), UNDEF(0x0), FLOAT(83.10498046875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8859999179840088), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.762996673583984), UNDEF(0x0), FLOAT(2.2779998779296875), UNDEF(0x0), FLOAT(6.292999267578125), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.689998626708984), UNDEF(0x0), FLOAT(76.46499633789062), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0859999656677246), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#E[1#100w2[autoE2]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40339), UNDEF(0x0), "<C1>True enough. Arkride Solutions just wouldn't be the", UNDEF(0x0), INT(10), UNDEF(0x0), 'same without you around.', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.440998077392578), UNDEF(0x0), FLOAT(1.4069995880126953), UNDEF(0x0), FLOAT(6.197999954223633), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.880996704101562), UNDEF(0x0), FLOAT(-163.6300048828125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6079998016357422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.451000213623047), UNDEF(0x0), FLOAT(1.4029998779296875), UNDEF(0x0), FLOAT(6.215999603271484), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.880996704101562), UNDEF(0x0), FLOAT(-163.6300048828125), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7699999809265137), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.00014999997802078724), UNDEF(0x0), FLOAT(4.999998782295734e-05), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.18000000715255737), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3019), UNDEF(0x0), INT(514), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(514), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), FLOAT(-0.010999999940395355), UNDEF(0x0), FLOAT(-0.0004999998491257429), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Left_eye', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(514), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(514), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3019), UNDEF(0x0), INT(515), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(-0.010999999940395355), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(157.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Right_eye', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(514), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(13), UNDEF(0x0), INT(16), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40340), UNDEF(0x0), '<C4>One minute to Grand Reset.', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[#20s9]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv09163', UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(1021), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.474998474121094), UNDEF(0x0), FLOAT(1.3379998207092285), UNDEF(0x0), FLOAT(6.24799919128418), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.069999694824219), UNDEF(0x0), FLOAT(89.7449951171875), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7189998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.48299789428711), UNDEF(0x0), FLOAT(1.3379998207092285), UNDEF(0x0), FLOAT(6.215000152587891), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.54999542236328), UNDEF(0x0), FLOAT(76.38497924804688), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7879996299743652), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40833), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40341), UNDEF(0x0), "<W800>Thank you... But I'm sorry. To Feri. To Quatre.", UNDEF(0x0), INT(10), UNDEF(0x0), 'To Nadia, Swin, and Lapis.', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.453998565673828), UNDEF(0x0), FLOAT(1.3319997787475586), UNDEF(0x0), FLOAT(6.2220001220703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8849999904632568), UNDEF(0x0), FLOAT(161.16497802734375), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8650000095367432), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.79999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.475997924804688), UNDEF(0x0), FLOAT(1.3409996032714844), UNDEF(0x0), FLOAT(6.226999282836914), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2749996185302734), UNDEF(0x0), FLOAT(165.80499267578125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7049999237060547), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.29999542236328), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40833), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40342), UNDEF(0x0), "<W800>I can't apologize enough... To Van and Renne.", UNDEF(0x0), INT(10), UNDEF(0x0), 'To Aaron, Risette, and Judith.', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40343), UNDEF(0x0), '<W800>And to Elaine, Bergard, and Shizuna as well...for all', UNDEF(0x0), INT(10), UNDEF(0x0), "the worry I've caused by keeping this to myself.", UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.445999145507812), UNDEF(0x0), FLOAT(1.4079999923706055), UNDEF(0x0), FLOAT(6.23699951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(24.68999481201172), UNDEF(0x0), FLOAT(-137.375), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.628000020980835), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7049999237060547), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(13.095996856689453), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(6.543998718261719), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.6919398307800293), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(149), UNDEF(0x0), FLOAT(1.6719398498535156), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), FLOAT(14.64699935913086), UNDEF(0x0), FLOAT(3.0380001068115234), UNDEF(0x0), FLOAT(6.451999664306641), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), FLOAT(13.747997283935547), UNDEF(0x0), FLOAT(2.6359996795654297), UNDEF(0x0), FLOAT(8.254997253417969), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(40809), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#20s8#330wG]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40344), UNDEF(0x0), '<W800>I really am a rotten employee through and through.', UNDEF(0x0), INT(10), UNDEF(0x0), "You're just going to have to fire me over it.", UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.491996765136719), UNDEF(0x0), FLOAT(2.758999824523926), UNDEF(0x0), FLOAT(6.7519989013671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.59000015258789), UNDEF(0x0), FLOAT(75.06500244140625), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7309999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.493999481201172), UNDEF(0x0), FLOAT(2.741999626159668), UNDEF(0x0), FLOAT(6.7519989013671875), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.59000015258789), UNDEF(0x0), FLOAT(75.10397338867188), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9619998931884766), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(12.753997802734375), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(6.368999481201172), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-22), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.009999997913837433), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#L[1#340w7]#G[6]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40345), UNDEF(0x0), "<C1><S5>Sackin' employees is something for the boss", UNDEF(0x0), INT(10), UNDEF(0x0), "to decide! YOU don't get a say!", UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40346), UNDEF(0x0), "<C1>And don't think I haven't realized...why you came to", UNDEF(0x0), INT(10), UNDEF(0x0), 'me in your school uniform two days back!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.490997314453125), UNDEF(0x0), FLOAT(2.5260000228881836), UNDEF(0x0), FLOAT(6.640998840332031), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-26.709999084472656), UNDEF(0x0), FLOAT(82.4639892578125), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.046999931335449), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.163999557495117), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.899993896484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#L_7#G[6]#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40347), UNDEF(0x0), '<C1>It was on purpose, to make you easier to turn down!<w2000>', UNDEF(0x0), INT(10), UNDEF(0x0), "<S5>So that nothin' could stop you from", UNDEF(0x0), INT(10), UNDEF(0x0), "bitin' this bullet!", UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.426998138427734), UNDEF(0x0), FLOAT(1.3889999389648438), UNDEF(0x0), FLOAT(6.173999786376953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.506999969482422), UNDEF(0x0), FLOAT(1.5639996528625488), UNDEF(0x0), FLOAT(7.038999557495117), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.458999633789062), UNDEF(0x0), FLOAT(1.5299997329711914), UNDEF(0x0), FLOAT(6.9720001220703125), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40817), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(512), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(513), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(13.095996856689453), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(6.543998718261719), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3021), UNDEF(0x0), INT(516), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(516), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(516), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv09161', UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[G]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40348), UNDEF(0x0), '<W800>Ahaha... Guilty as charged. Turns out I really have', UNDEF(0x0), INT(10), UNDEF(0x0), 'gotten sneakier.', UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.5), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.413997650146484), UNDEF(0x0), FLOAT(1.4049997329711914), UNDEF(0x0), FLOAT(6.184999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.940994262695312), UNDEF(0x0), FLOAT(-118.0999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.622999906539917), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv09164', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(105), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeskBanLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.00014999997802078724), UNDEF(0x0), FLOAT(4.999998782295734e-05), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.07999998331069946), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.4679999351501465), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(-311.9139404296875), UNDEF(0x0), FLOAT(20.930999755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.622999906539917), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(-311.4229736328125), UNDEF(0x0), FLOAT(338.4239501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.0479998588562012), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(-312.06298828125), UNDEF(0x0), FLOAT(322.2529296875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5879998207092285), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(-312.1300048828125), UNDEF(0x0), FLOAT(344.0789794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-1.6640000343322754), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(-312.656982421875), UNDEF(0x0), FLOAT(27.28699493408203), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.47699999809265137), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(-312.3079833984375), UNDEF(0x0), FLOAT(10.958999633789062), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-0.8259999752044678), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(-312.5279541015625), UNDEF(0x0), FLOAT(26.203994750976562), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.309999942779541), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(-312.6219482421875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-1.7769999504089355), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(-312.12890625), UNDEF(0x0), FLOAT(41.90199279785156), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-1.044999599456787), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(-312.06494140625), UNDEF(0x0), FLOAT(28.277000427246094), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(-311.7879638671875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(1.7170000076293945), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(-312.5029296875), UNDEF(0x0), FLOAT(310.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(12.753997802734375), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(6.368999481201172), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(8.891998291015625), UNDEF(0x0), FLOAT(-310.9959716796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(8.891998291015625), UNDEF(0x0), FLOAT(-310.9959716796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(8.891998291015625), UNDEF(0x0), FLOAT(-310.9959716796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(8.891998291015625), UNDEF(0x0), FLOAT(-310.9959716796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(8.891998291015625), UNDEF(0x0), FLOAT(-310.9959716796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(8.891998291015625), UNDEF(0x0), FLOAT(-310.9959716796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(8.891998291015625), UNDEF(0x0), FLOAT(-310.9959716796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(8.891998291015625), UNDEF(0x0), FLOAT(-310.9959716796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(8.891998291015625), UNDEF(0x0), FLOAT(-310.9959716796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(8.891998291015625), UNDEF(0x0), FLOAT(-310.9959716796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0), FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(8.891998291015625), UNDEF(0x0), FLOAT(-310.9959716796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(8.891998291015625), UNDEF(0x0), FLOAT(-310.9959716796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[3]#M[8+3]#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5709998607635498), UNDEF(0x0), FLOAT(9.48699951171875), UNDEF(0x0), FLOAT(-311.576904296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0209999084472656), UNDEF(0x0), FLOAT(-76.66000366210938), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6869997978210449), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5679998397827148), UNDEF(0x0), FLOAT(9.481998443603516), UNDEF(0x0), FLOAT(-311.56689453125), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2609996795654297), UNDEF(0x0), FLOAT(-75.94000244140625), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7719998359680176), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(512), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(513), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[6]#M_6#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(13), UNDEF(0x0), INT(16), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40349), UNDEF(0x0), '<C4>Grand Reset in T-minus 30 seconds. 29...', UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[1]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5439999103546143), UNDEF(0x0), FLOAT(9.4219970703125), UNDEF(0x0), FLOAT(-311.64892578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.97899627685547), UNDEF(0x0), FLOAT(-158.8599853515625), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.741999626159668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.4859999418258667), UNDEF(0x0), FLOAT(9.342998504638672), UNDEF(0x0), FLOAT(-311.6968994140625), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.258995056152344), UNDEF(0x0), FLOAT(-160.4599609375), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0229997634887695), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(246), UNDEF(0x0), 'sound.PlayVoiceCountdownLaegjarn1', UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), FLOAT(3.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[6]#M[F]#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#L_7#G[6]#M[F]#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40353), UNDEF(0x0), 'Grgh, enough is enough! Just give this crap a rest,', UNDEF(0x0), INT(10), UNDEF(0x0), 'damn it!', UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L[117]#G[6]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(105), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.753000020980835), UNDEF(0x0), FLOAT(0.753000020980835), UNDEF(0x0), FLOAT(0.753000020980835), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.762996673583984), UNDEF(0x0), FLOAT(1.5029997825622559), UNDEF(0x0), FLOAT(6.355998992919922), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.698997497558594), UNDEF(0x0), FLOAT(30.37999725341797), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7669999599456787), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.399993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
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
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40822), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40823), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40824), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40825), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.715999603271484), UNDEF(0x0), FLOAT(1.429999828338623), UNDEF(0x0), FLOAT(6.3639984130859375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.0989990234375), UNDEF(0x0), FLOAT(27.779998779296875), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0779995918273926), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#L[#30s1]#G[#30s5]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41620), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(12.472000122070312), UNDEF(0x0), FLOAT(1.2529997825622559), UNDEF(0x0), FLOAT(6.229999542236328), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), 'Up_Point', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41177), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41120), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.428997039794922), UNDEF(0x0), FLOAT(1.250999927520752), UNDEF(0x0), FLOAT(6.206998825073242), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.90099334716797), UNDEF(0x0), FLOAT(-119.01998901367188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5479998588562012), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.420997619628906), UNDEF(0x0), FLOAT(1.2729997634887695), UNDEF(0x0), FLOAT(6.202999114990234), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.02099609375), UNDEF(0x0), FLOAT(-118.5), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9689998626708984), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40822), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40823), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40824), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40825), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41166), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41178), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41439), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3022), UNDEF(0x0), INT(517), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.2699999809265137), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(517), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(514), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(516), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-16.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.227999687194824), UNDEF(0x0), FLOAT(0.9909999370574951), UNDEF(0x0), FLOAT(6.621999740600586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.625), UNDEF(0x0), FLOAT(0.4729999303817749), UNDEF(0x0), FLOAT(8.299999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9159998893737793), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(6.993000030517578), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4670000076293945), UNDEF(0x0), FLOAT(0.5889999866485596), UNDEF(0x0), FLOAT(8.097000122070312), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.6219396591186523), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(1.3719396591186523), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(1.5719399452209473), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(1.471940040588379), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), FLOAT(14.841999053955078), UNDEF(0x0), FLOAT(1.747999668121338), UNDEF(0x0), FLOAT(5.98699951171875), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), FLOAT(14.953998565673828), UNDEF(0x0), FLOAT(2.0239992141723633), UNDEF(0x0), FLOAT(5.812999725341797), UNDEF(0x0), FLOAT(242.93597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.5719399452209473), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(1.651939868927002), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(150), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(514), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(516), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3023), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(116), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(6.934000015258789), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(116), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40066), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40841), UNDEF(0x0), 'open1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(11049), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41158), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(87.0579833984375), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(3.565999984741211), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(7.684999465942383), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvFootSE_02', UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.34999990463256836), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#E_E#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.049999237060547), UNDEF(0x0), FLOAT(0.9139997959136963), UNDEF(0x0), FLOAT(7.454999923706055), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.792999267578125), UNDEF(0x0), FLOAT(104.60598754882812), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9619998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.245998382568359), UNDEF(0x0), FLOAT(1.0029997825622559), UNDEF(0x0), FLOAT(7.556999206542969), UNDEF(0x0), FLOAT(3.799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7929997444152832), UNDEF(0x0), FLOAT(102.68597412109375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(3.799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.852999687194824), UNDEF(0x0), FLOAT(3.799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40822), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40823), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40824), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40825), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40833), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41121), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(517), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(517), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.42599868774414), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(6.163000106811523), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.022998809814453), UNDEF(0x0), FLOAT(-178.22198486328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.255000114440918), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.048999786376953), UNDEF(0x0), FLOAT(0.9859998226165771), UNDEF(0x0), FLOAT(6.447999954223633), UNDEF(0x0), FLOAT(3.59999942779541), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.481998443603516), UNDEF(0x0), FLOAT(172.82598876953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.59999942779541), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6669998168945312), UNDEF(0x0), FLOAT(3.59999942779541), UNDEF(0x0), INT(0), UNDEF(0x0)],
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
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40813), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40814), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40815), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40818), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40819), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40821), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40822), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40823), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40824), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40825), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40816), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40820), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40832), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40833), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40834), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(20.285995483398438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.929998397827148), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.27099609375), UNDEF(0x0), FLOAT(1.119999885559082), UNDEF(0x0), FLOAT(7.864999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.600997924804688), UNDEF(0x0), FLOAT(-16.93199920654297), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.9679994583129883), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.501998901367188), UNDEF(0x0), FLOAT(1.4479999542236328), UNDEF(0x0), FLOAT(7.877998352050781), UNDEF(0x0), INT(9), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.840999603271484), UNDEF(0x0), FLOAT(-5.371999740600586), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(9), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.757999420166016), UNDEF(0x0), INT(9), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41044), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41366), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3024), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_04

    CallFunction("EVENT_BEGIN", [INT(1071)])
    CallFunction("camera_lookat", [FLOAT(12.702999114990234), FLOAT(1.4519996643066406), FLOAT(6.342998504638672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.039997100830078), FLOAT(62.75999450683594), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.9419994354248047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_4_13'])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evcetc_022', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3008), 'event/evcetc_048', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3009), 'event/ev3final__071', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3010), 'event/ev3vis_21', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3011), 'event/evmd40_00', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3012), 'event/evmd40_00b', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3013), 'event/evmd40_00c', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3014), 'event/evmd40_00d', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3015), 'event/evmd40_00e', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3016), 'event/evmd40_00f', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3017), 'event/evmd40_00g', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3018), 'event/ev3etc_04b', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3019), 'event/ev3my02C_28_00_01a', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3021), 'event/ev3final__071b', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3022), 'event/ev3final__071c', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3023), 'event/evcetc_041', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3024), 'event/ev3my04_14_08_00', INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(12), '', '', INT(0)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    CallFunction("chr_create", [INT(105), '', '', INT(0)])
    CallFunction("chr_create", [INT(149), '', '', INT(0)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(9), '', '', INT(0)])
    CallFunction("chr_create", [INT(140), '', '', INT(0)])
    CallFunction("chr_create", [INT(150), '', '', INT(0)])
    CallFunction("chr_create", [INT(167), '', '', INT(0)])
    CallFunction("chr_create", [INT(179), '', '', INT(0)])
    CallFunction("chr_create", [INT(129), '', '', INT(0)])
    CallFunction("chr_create", [INT(176), '', '', INT(0)])
    CallFunction("chr_create", [INT(153), '', '', INT(0)])
    CallFunction("chr_create", [INT(116), '', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'equ0301', '', INT(0)])
    CallFunction("chr_create", [INT(40802), 'equ0301_c00', '', INT(0)])
    CallFunction("chr_create", [INT(40803), 'equ0301_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40601), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40602), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40603), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40604), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40605), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40606), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40607), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40608), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40609), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40809), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40810), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40811), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40812), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40813), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40814), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40815), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40816), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40817), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40818), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40819), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40820), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40821), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40822), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40823), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40824), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40825), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40832), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40833), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40834), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [INT(40841), 'g00dor03', '', or1(INT(4), INT(8))])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(12), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(19), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(105), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(149), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(63), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(21), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(9), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(140), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(150), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(167), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(179), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(129), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(176), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(153), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(116), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40802), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40803), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40601), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40602), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40603), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40604), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40605), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40606), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40607), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40608), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40609), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40809), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40810), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40811), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40812), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40813), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40814), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40815), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40816), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40817), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40818), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40819), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40820), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40821), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40822), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40823), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40824), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40825), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40832), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40833), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40834), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40841), INT(0), INT(0)])
    CallFunction("chr_change_skin", [INT(129), 'chr5315_c15', INT(0)])
    CallFunction("chr_change_skin", [INT(153), 'chr0305_c01', INT(0)])
    CallFunction("chr_load_replace_material", [INT(116), INT(10), 'fc_chr5311_00'])
    CallFunction("chr_set_replace_material_enable", [INT(116), INT(10), INT(1)])
    CallFunction("chr_set_flag", [INT(40801), INT(8)])
    CallFunction("chr_set_flag", [INT(40802), INT(8)])
    CallFunction("chr_set_flag", [INT(40803), INT(8)])
    CallFunction("chr_set_flag", [INT(40601), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40602), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40603), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40604), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40605), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40606), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40607), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40608), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40609), or1(INT(8), INT(2))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(500), INT(40801), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    Command("SetAnimation", [INT(129), INT(2), 'AniEvRyoteMaeLoop', INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(503), INT(140), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(1), FLOAT(0.5), FLOAT(0.0), '', or1(INT(3), INT(1))])
    CallFunction("chr_set_specular", [INT(140), INT(0), multiply(FLOAT(2.0), FLOAT(0.6599998474121094)), multiply(FLOAT(5.0), FLOAT(0.6599998474121094)), INT(0), INT(3), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(140), FLOAT(0.5), INT(0), INT(2)])
    CallFunction("chr_set_specular", [INT(150), INT(0), multiply(FLOAT(2.0), FLOAT(0.6599998474121094)), multiply(FLOAT(5.0), FLOAT(0.6599998474121094)), INT(0), INT(3), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(150), FLOAT(0.5), INT(0), INT(2)])
    CallFunction("CHR_ERASE", [INT(0)])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("CHR_ERASE", [INT(3)])
    CallFunction("CHR_ERASE", [INT(4)])
    CallFunction("CHR_ERASE", [INT(5)])
    CallFunction("CHR_ERASE", [INT(6)])
    CallFunction("CHR_ERASE", [INT(10)])
    CallFunction("CHR_ERASE", [INT(11)])
    CallFunction("CHR_ERASE", [INT(12)])
    CallFunction("CHR_ERASE", [INT(19)])
    CallFunction("CHR_ERASE", [INT(17)])
    CallFunction("CHR_ERASE", [INT(18)])
    CallFunction("CHR_ERASE", [INT(173)])
    CallFunction("CHR_ERASE", [INT(24)])
    CallFunction("CHR_ERASE", [INT(23)])
    CallFunction("CHR_ERASE", [INT(169)])
    CallFunction("CHR_ERASE", [INT(63)])
    CallFunction("CHR_ERASE", [INT(21)])
    CallFunction("CHR_ERASE", [INT(20)])
    CallFunction("CHR_ERASE", [INT(22)])
    CallFunction("CHR_ERASE", [INT(105)])
    CallFunction("CHR_ERASE", [INT(149)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3011), INT(504), INT(40601), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), 'Up_Point', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3012), INT(505), INT(40602), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), 'Up_Point', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3013), INT(506), INT(40603), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), 'Up_Point', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3014), INT(507), INT(40604), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), 'Up_Point', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3015), INT(508), INT(40605), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), 'Up_Point', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3016), INT(509), INT(40606), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), 'Up_Point', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3017), INT(510), INT(40607), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), 'Up_Point', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3012), INT(511), INT(40608), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.0), 'Up_Point', INT(3)])
    CallFunction("effect_set_color", [INT(65535), INT(511), FLOAT(0.6999998092651367), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("chr_create_joint_controller", [INT(40809), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40810), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40811), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40812), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40813), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40814), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40815), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40816), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40817), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40818), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40819), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40820), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40821), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40822), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40823), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40824), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40825), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40832), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40833), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40834), 'world'])
    CallFunction("chr_set_joint_scl", [INT(40809), 'world', FLOAT(0.1499999761581421), FLOAT(0.1499999761581421), FLOAT(0.1499999761581421), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40810), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40811), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40812), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40813), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40814), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40815), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40816), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40817), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40818), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40819), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40820), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40821), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40822), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40823), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40824), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40825), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40832), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40833), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40834), 'world', FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40809), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40810), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40811), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40812), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40813), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40814), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40815), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40816), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40817), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40818), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40819), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40820), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40821), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40822), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40823), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40824), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40825), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40832), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40833), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40834), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("set_flag", [INT(125)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40809), INT(105), FLOAT(1.6719398498535156)])
    CallFunction("chr_set_flag", [INT(105), INT(16)])
    CallFunction("chr_set_flag", [INT(105), INT(16)])
    CallFunction("chr_set_flag", [INT(0), INT(16)])
    CallFunction("chr_set_flag", [INT(2), INT(16)])
    CallFunction("chr_set_flag", [INT(3), INT(16)])
    CallFunction("chr_set_flag", [INT(6), INT(16)])
    CallFunction("chr_set_flag", [INT(4), INT(16)])
    CallFunction("chr_set_flag", [INT(10), INT(16)])
    CallFunction("chr_set_flag", [INT(5), INT(16)])
    CallFunction("chr_set_flag", [INT(11), INT(16)])
    CallFunction("chr_set_flag", [INT(19), INT(16)])
    CallFunction("chr_set_flag", [INT(12), INT(16)])
    CallFunction("chr_set_flag", [INT(149), INT(16)])
    CallFunction("chr_set_flag", [INT(17), INT(16)])
    CallFunction("chr_set_flag", [INT(18), INT(16)])
    CallFunction("chr_set_flag", [INT(173), INT(16)])
    CallFunction("chr_set_flag", [INT(24), INT(16)])
    CallFunction("chr_set_flag", [INT(23), INT(16)])
    CallFunction("chr_set_flag", [INT(169), INT(16)])
    CallFunction("chr_set_flag", [INT(63), INT(16)])
    CallFunction("chr_set_flag", [INT(21), INT(16)])
    CallFunction("chr_set_flag", [INT(20), INT(16)])
    CallFunction("chr_set_flag", [INT(22), INT(16)])
    CallFunction("chr_face", [INT(1), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(9), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(129), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(140), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(150), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(167), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(176), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(179), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(153), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(116), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(105), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(0), '#L_7#G[1]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(2), '#L_7#G[4]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(3), '#L_7#G[1]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(6), '#L_7#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(4), '#L_7#G[4]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(10), '#L_7#G[4]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(5), '#L_0#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_7#G[4]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(19), '#L_0#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(12), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(149), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#L_7#G[4]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#L_7#G[4]#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEv09161Loop', INT(0)])
    Command("SetAnimation", [INT(150), INT(2), 'AniEvRyoteSiriLoop', INT(0)])
    CallFunction("map_set_light_color", [FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), FLOAT(0.0), INT(0), INT(-1)])
    CallFunction("map_set_shadow_color", [FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("chr_attach_chr", [INT(40609), '', INT(40601), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_attach_chr", [INT(40609), '', INT(40602), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_attach_chr", [INT(40609), '', INT(40603), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_attach_chr", [INT(40609), '', INT(40604), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_attach_chr", [INT(40609), '', INT(40605), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_attach_chr", [INT(40609), '', INT(40606), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_attach_chr", [INT(40609), '', INT(40607), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_attach_chr", [INT(40609), '', INT(40608), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_create_joint_controller", [INT(40601), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40602), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40603), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40604), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40605), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40606), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40607), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40608), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40601), 'Up_Point'])
    CallFunction("chr_create_joint_controller", [INT(40602), 'Up_Point'])
    CallFunction("chr_create_joint_controller", [INT(40603), 'Up_Point'])
    CallFunction("chr_create_joint_controller", [INT(40604), 'Up_Point'])
    CallFunction("chr_create_joint_controller", [INT(40605), 'Up_Point'])
    CallFunction("chr_create_joint_controller", [INT(40606), 'Up_Point'])
    CallFunction("chr_create_joint_controller", [INT(40607), 'Up_Point'])
    CallFunction("chr_create_joint_controller", [INT(40608), 'Up_Point'])
    CallFunction("chr_set_joint_rot", [INT(40602), 'world', INT(0), INT(0), INT(-45), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40603), 'world', INT(0), INT(0), INT(45), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40604), 'world', INT(0), INT(0), INT(-90), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40605), 'world', INT(0), INT(0), INT(90), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40606), 'world', INT(0), INT(0), INT(-135), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40607), 'world', INT(0), INT(0), INT(135), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40608), 'world', INT(0), INT(0), INT(180), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_pos", [INT(40601), 'Up_Point', INT(0), FLOAT(0.3999999761581421), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_pos", [INT(40602), 'Up_Point', INT(0), FLOAT(0.3999999761581421), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_pos", [INT(40603), 'Up_Point', INT(0), FLOAT(0.3999999761581421), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_pos", [INT(40604), 'Up_Point', INT(0), FLOAT(0.3999999761581421), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_pos", [INT(40605), 'Up_Point', INT(0), FLOAT(0.3999999761581421), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_pos", [INT(40606), 'Up_Point', INT(0), FLOAT(0.3999999761581421), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_pos", [INT(40607), 'Up_Point', INT(0), FLOAT(0.3999999761581421), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_pos", [INT(40608), 'Up_Point', INT(0), FLOAT(0.3999999761581421), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_rim_power", [INT(1), INT(8), INT(0), INT(3), INT(0), INT(0)])
    CallFunction("chr_set_specular", [INT(1), INT(5), INT(5), INT(5), FLOAT(0.0), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_load_model", [INT(1), INT(0), 'ef_obj_b028', INT(0)])
    CallFunction("chr_detach_obj", [INT(1), INT(0)])
    CallFunction("chr_attach_obj", [INT(1), INT(0), 'Face_Root', ''])
    CallFunction("chr_attach_set_offset", [INT(1), INT(0), INT(0), FLOAT(0.0029999995604157448), FLOAT(-0.0014999997802078724), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("chr_attach_set_alpha", [INT(1), INT(0), FLOAT(0.7999999523162842), INT(0), INT(0)])
    CallFunction("chr_start_eye_dart", [INT(105), FLOAT(0.0002999999560415745), FLOAT(9.999997564591467e-05), FLOAT(0.09999999403953552), FLOAT(0.15999996662139893)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvKintyoLoop', INT(0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvKintyoLoop', INT(0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvKintyo3Loop', INT(0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvKintyoLoop', INT(0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvKintyoLoop', INT(0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvKintyo2Loop', INT(0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvKintyoLoop', INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_26"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(17), LoadResult(0)])

    Label("Loc_26")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_27"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(18), LoadResult(0)])

    Label("Loc_27")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_28"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(173), LoadResult(0)])

    Label("Loc_28")

    CallFunction("chr_set_pos", [INT(1), FLOAT(12.444999694824219), FLOAT(0.0), FLOAT(6.220998764038086), FLOAT(62.93598937988281)])
    CallFunction("chr_set_pos", [INT(9), FLOAT(12.930000305175781), FLOAT(0.0), FLOAT(2.3559999465942383), FLOAT(352.8359375)])
    CallFunction("chr_set_pos", [INT(129), FLOAT(11.35799789428711), FLOAT(0.0), FLOAT(1.6059999465942383), FLOAT(12.423999786376953)])
    CallFunction("chr_set_pos", [INT(140), FLOAT(9.930000305175781), FLOAT(0.0), FLOAT(5.767999649047852), FLOAT(80.33798217773438)])
    CallFunction("chr_set_pos", [INT(150), FLOAT(9.106998443603516), FLOAT(0.0), FLOAT(8.454998016357422), FLOAT(126.4119873046875)])
    CallFunction("chr_set_pos", [INT(167), FLOAT(11.34000015258789), FLOAT(0.0), FLOAT(7.995998382568359), FLOAT(146.21795654296875)])
    CallFunction("chr_set_pos", [INT(176), FLOAT(8.458000183105469), FLOAT(0.0), FLOAT(2.26200008392334), FLOAT(45.06599426269531)])
    CallFunction("chr_set_pos", [INT(179), FLOAT(9.277999877929688), FLOAT(0.0), FLOAT(1.811999797821045), FLOAT(36.17498779296875)])
    CallFunction("chr_set_pos", [INT(153), FLOAT(11.830997467041016), FLOAT(0.0), FLOAT(0.6679999828338623), FLOAT(6.5019989013671875)])
    CallFunction("chr_set_pos", [INT(116), FLOAT(3.4709997177124023), FLOAT(0.0), FLOAT(5.012998580932617), FLOAT(310.083984375)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(6.092998504638672), FLOAT(1.109999656677246), FLOAT(5.341999053955078), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40802), FLOAT(8.08599853515625), FLOAT(1.114999771118164), FLOAT(0.5289998054504395), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40803), FLOAT(6.73699951171875), FLOAT(1.119999885559082), FLOAT(-4.5019989013671875), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40801), FLOAT(90.0), FLOAT(50.0), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40802), FLOAT(90.0), FLOAT(85.0), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40803), FLOAT(90.0), FLOAT(125.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40609), FLOAT(12.753997802734375), FLOAT(1.4839997291564941), FLOAT(6.368999481201172), FLOAT(62.93598937988281)])
    CallFunction("chr_set_pos", [INT(40809), FLOAT(14.308998107910156), FLOAT(2.673999786376953), FLOAT(7.142999649047852), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40810), FLOAT(14.493999481201172), FLOAT(2.7729997634887695), FLOAT(6.7389984130859375), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40811), FLOAT(13.876998901367188), FLOAT(2.5109996795654297), FLOAT(7.906000137329102), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40812), FLOAT(13.841999053955078), FLOAT(2.817999839782715), FLOAT(7.944999694824219), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40813), FLOAT(14.527000427246094), FLOAT(2.446000099182129), FLOAT(6.678998947143555), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40814), FLOAT(14.053997039794922), FLOAT(2.5739994049072266), FLOAT(7.58799934387207), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40815), FLOAT(14.703998565673828), FLOAT(2.670999526977539), FLOAT(6.306999206542969), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40816), FLOAT(14.64699935913086), FLOAT(3.0380001068115234), FLOAT(6.451999664306641), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40817), FLOAT(14.062000274658203), FLOAT(2.88700008392334), FLOAT(7.559000015258789), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40818), FLOAT(14.118999481201172), FLOAT(2.299999237060547), FLOAT(7.455999374389648), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40819), FLOAT(14.747997283935547), FLOAT(2.304999351501465), FLOAT(6.260000228881836), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40820), FLOAT(13.747997283935547), FLOAT(2.6359996795654297), FLOAT(8.254997253417969), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40821), FLOAT(14.09000015258789), FLOAT(1.940000057220459), FLOAT(7.487998962402344), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40822), FLOAT(13.837997436523438), FLOAT(2.09999942779541), FLOAT(7.947999954223633), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40823), FLOAT(13.82699966430664), FLOAT(1.8020000457763672), FLOAT(7.910999298095703), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40824), FLOAT(13.578998565673828), FLOAT(1.9869999885559082), FLOAT(8.40999984741211), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40825), FLOAT(13.595996856689453), FLOAT(1.686999797821045), FLOAT(8.338996887207031), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40832), FLOAT(14.483997344970703), FLOAT(2.102999687194824), FLOAT(6.705999374389648), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40833), FLOAT(14.55099868774414), FLOAT(1.7690000534057617), FLOAT(6.556999206542969), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40834), FLOAT(14.725997924804688), FLOAT(2.0369997024536133), FLOAT(6.2519989013671875), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40841), FLOAT(3.2079992294311523), FLOAT(0.04999999701976776), FLOAT(5.631999969482422), INT(120)])
    CallFunction("wait", [INT(0)])
    CallFunction("map_set_color", [FLOAT(0.753000020980835), FLOAT(0.753000020980835), FLOAT(0.753000020980835), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3009), INT(512), INT(1), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(2.0), 'Center_Point', INT(3)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3010), INT(513), INT(1), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("chr_look_chr", [INT(9), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(129), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(140), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(150), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(167), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(176), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(179), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(153), INT(1), INT(0)])
    CallFunction("CHR_DISABLE", [INT(9)])
    CallFunction("CHR_DISABLE", [INT(129)])
    CallFunction("CHR_DISABLE", [INT(153)])
    CallFunction("CHR_DISABLE", [INT(176)])
    CallFunction("CHR_DISABLE", [INT(179)])
    CallFunction("CHR_DISABLE", [INT(140)])
    CallFunction("CHR_DISABLE", [INT(150)])
    CallFunction("CHR_DISABLE", [INT(167)])
    CallFunction("CHR_DISABLE", [INT(116)])
    CallFunction("CHR_DISABLE", [INT(0)])
    CallFunction("CHR_DISABLE", [INT(2)])
    CallFunction("CHR_DISABLE", [INT(3)])
    CallFunction("CHR_DISABLE", [INT(4)])
    CallFunction("CHR_DISABLE", [INT(5)])
    CallFunction("CHR_DISABLE", [INT(6)])
    CallFunction("CHR_DISABLE", [INT(10)])
    CallFunction("CHR_DISABLE", [INT(11)])
    CallFunction("CHR_DISABLE", [INT(12)])
    CallFunction("CHR_DISABLE", [INT(19)])
    CallFunction("CHR_DISABLE", [INT(105)])
    CallFunction("CHR_DISABLE", [INT(149)])
    CallFunction("CHR_DISABLE", [INT(17)])
    CallFunction("CHR_DISABLE", [INT(18)])
    CallFunction("CHR_DISABLE", [INT(173)])
    CallFunction("CHR_DISABLE", [INT(24)])
    CallFunction("CHR_DISABLE", [INT(23)])
    CallFunction("CHR_DISABLE", [INT(169)])
    CallFunction("CHR_DISABLE", [INT(63)])
    CallFunction("CHR_DISABLE", [INT(21)])
    CallFunction("CHR_DISABLE", [INT(20)])
    CallFunction("CHR_DISABLE", [INT(22)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(12.70199966430664), FLOAT(1.4239997863769531), FLOAT(6.344999313354492), INT(4), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.246997833251953), FLOAT(62.78599548339844), FLOAT(-0.0), INT(4), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7819995880126953), INT(4), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(4), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(40609), FLOAT(12.753997802734375), FLOAT(1.4839997291564941), FLOAT(6.368999481201172), FLOAT(0.09999999403953552), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40609), FLOAT(0.5), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(42006), FLOAT(-8.0), INT(1), FLOAT(0.0), FLOAT(0.7999999523162842), INT(20), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42011), FLOAT(-14.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(20), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42151), FLOAT(-14.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(20), INT(0), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_joint_pos", [INT(40601), 'Up_Point', INT(0), FLOAT(0.1499999761581421), INT(0), INT(0), FLOAT(5.0), INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40602), 'Up_Point', INT(0), FLOAT(0.1499999761581421), INT(0), INT(0), FLOAT(5.0), INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40603), 'Up_Point', INT(0), FLOAT(0.1499999761581421), INT(0), INT(0), FLOAT(5.0), INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40604), 'Up_Point', INT(0), FLOAT(0.1499999761581421), INT(0), INT(0), FLOAT(5.0), INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40605), 'Up_Point', INT(0), FLOAT(0.1499999761581421), INT(0), INT(0), FLOAT(5.0), INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40606), 'Up_Point', INT(0), FLOAT(0.1499999761581421), INT(0), INT(0), FLOAT(5.0), INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40607), 'Up_Point', INT(0), FLOAT(0.1499999761581421), INT(0), INT(0), FLOAT(5.0), INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40608), 'Up_Point', INT(0), FLOAT(0.1499999761581421), INT(0), INT(0), FLOAT(5.0), INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), FLOAT(0.2999999523162842), FLOAT(5.0), INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), FLOAT(0.2999999523162842), FLOAT(5.0), INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), FLOAT(0.2999999523162842), FLOAT(5.0), INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), FLOAT(0.2999999523162842), FLOAT(5.0), INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(508), FLOAT(0.2999999523162842), FLOAT(5.0), INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(509), FLOAT(0.2999999523162842), FLOAT(5.0), INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(510), FLOAT(0.2999999523162842), FLOAT(5.0), INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(511), FLOAT(0.5), FLOAT(5.0), INT(3)])
    CallFunction("sound_play_se", [INT(41177), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-10.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.416999816894531), FLOAT(1.3799996376037598), FLOAT(6.184000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(12.253997802734375), FLOAT(1.419999599456787), FLOAT(6.9889984130859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(16.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.437000274658203), FLOAT(1.3889999389648438), FLOAT(6.188999176025391), INT(10), INT(2), INT(-1)])
    CallFunction("camera_eye", [FLOAT(12.2239990234375), FLOAT(1.4229998588562012), FLOAT(7.054998397827148), INT(10), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(10), INT(2), INT(-1)])
    CallFunction("CHR_ENABLE", [INT(9)])
    CallFunction("CHR_ENABLE", [INT(129)])
    CallFunction("CHR_ENABLE", [INT(153)])
    CallFunction("CHR_ENABLE", [INT(176)])
    CallFunction("CHR_ENABLE", [INT(179)])
    CallFunction("CHR_ENABLE", [INT(105)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("mes_set_auto", [INT(1)])
    CallFunction("chr_set_display_name", [INT(105), 'Voz'])
    Command("Cmd_text_06", [INT(105), '<#L_7#G[6]#M_6#B_0#S_1>', INT(11), INT(40314), '<S5><C1>Para com isso, Agnès!'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(1), '#L[#60s0]#G[#60s2]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(1), INT(40809), FLOAT(0.6999998092651367)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(105), ''])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.404998779296875), FLOAT(2.4469995498657227), FLOAT(7.0279998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-25.625999450683594), FLOAT(72.8079833984375), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.2760000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.34000015258789), FLOAT(2.5109996795654297), FLOAT(7.125999450683594), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-24.945999145507812), FLOAT(71.3280029296875), FLOAT(-2.0), INT(15), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.1449995040893555), INT(15), INT(0), INT(-1)])
    CallFunction("CHR_ENABLE", [INT(9)])
    CallFunction("CHR_ENABLE", [INT(129)])
    CallFunction("CHR_ENABLE", [INT(153)])
    CallFunction("CHR_ENABLE", [INT(176)])
    CallFunction("CHR_ENABLE", [INT(179)])
    CallFunction("CHR_ENABLE", [INT(140)])
    CallFunction("CHR_ENABLE", [INT(150)])
    CallFunction("CHR_ENABLE", [INT(167)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    CallFunction("sound_play_se", [INT(41521), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(40809), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_look_chr", [INT(9), INT(40809), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_chr", [INT(129), INT(40809), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_chr", [INT(140), INT(40809), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_chr", [INT(150), INT(40809), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_chr", [INT(167), INT(40809), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_chr", [INT(176), INT(40809), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_chr", [INT(179), INT(40809), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_chr", [INT(153), INT(40809), FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEv09162', FLOAT(0.6999998092651367)])
    CallFunction("mes_set_chr_text_color_rgb", [INT(1), INT(222), INT(255), INT(252)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', INT(11), INT(40315), 'Pai...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(9), 'Kincaid'])
    Command("Cmd_text_06", [INT(9), '<#E_2#M_2#B_0>', INT(11), INT(40316), 'Acho que não foi difícil nos encontrar.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(14.337997436523438), FLOAT(2.5749998092651367), FLOAT(7.1529998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.635997772216797), FLOAT(78.51397705078125), FLOAT(-5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.6539993286132812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.32699966430664), FLOAT(2.589999198913574), FLOAT(7.166999816894531), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.70599365234375), FLOAT(75.36798095703125), FLOAT(-3.0), INT(15), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3219995498657227), INT(15), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("EV_04_14_04_Genesis_Eff_On", [INT(0)])
    CallFunction("CHR_DISABLE", [INT(9)])
    CallFunction("CHR_DISABLE", [INT(129)])
    CallFunction("CHR_DISABLE", [INT(153)])
    CallFunction("CHR_DISABLE", [INT(176)])
    CallFunction("CHR_DISABLE", [INT(179)])
    CallFunction("CHR_DISABLE", [INT(140)])
    CallFunction("CHR_DISABLE", [INT(150)])
    CallFunction("CHR_DISABLE", [INT(167)])
    CallFunction("SOUND_PLAY_BGM", [INT(5205), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    Command("SetAnimation", [INT(105), INT(3), 'AniEvKaiwaSimple', INT(-1), FLOAT(0.8999998569488525)])
    CallFunction("chr_set_animeclip_weight", [INT(105), FLOAT(0.2999999523162842), FLOAT(0.5), INT(3)])
    CallFunction("map_reset_light_color", [FLOAT(0.0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(105), '<#L_7#G[4]#M_6#B_0#S_1>', INT(11), INT(40317), '<C1>Quantas vezes eu tenho que te dizer?!', INT(10), 'Você não precisa carregar esse fardo!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(105), '<#L[#70s1#230w7]#G[4]#M_6#B_0#S_1>', INT(11), INT(40318), '<C1>Pense na sua mãe... Você vai mesmo', INT(10), 'seguir o mesmo caminho que ela?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(12.435997009277344), FLOAT(1.3829998970031738), FLOAT(6.18699836730957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(21.77399444580078), FLOAT(-154.6319580078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8529999256134033), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.454998016357422), FLOAT(1.3989996910095215), FLOAT(6.21299934387207), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(25.527999877929688), FLOAT(-148.572998046875), FLOAT(-0.0), INT(15), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9659998416900635), INT(15), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("terminate", [INT(105), INT(3)])
    CallFunction("CHR_ENABLE", [INT(129)])
    CallFunction("CHR_ENABLE", [INT(176)])
    CallFunction("CHR_ENABLE", [INT(179)])
    CallFunction("CHR_ENABLE", [INT(153)])
    CallFunction("EV_04_14_04_Genesis_Eff_On", [INT(1)])
    CallFunction("chr_set_rim_power", [INT(1), INT(15), INT(0), INT(3), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(40609), FLOAT(12.993000030517578), FLOAT(1.4839997291564941), FLOAT(6.490999221801758), FLOAT(62.93598937988281)])
    CallFunction("map_set_light_color", [FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), FLOAT(0.0), INT(0), INT(-1)])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.6999998092651367)])
    CallFunction("CHR_HEAD_NO", [INT(1), FLOAT(0.8499999046325684), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(1), '<#E[#60s9]#M_0#B_0>', INT(11), INT(40319), 'Não é a mesma coisa, então não se preocupe.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E[#60sQ]#M_0#B_0>', INT(11), INT(40320), 'Claro, eu só estou te preocupando... Mas, por favor,', INT(10), 'me deixe carregar um pouco desse peso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_rim_power", [INT(1), INT(11), INT(0), INT(3), INT(0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(14.395000457763672), FLOAT(2.4019994735717773), FLOAT(6.931999206542969), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-26.02599334716797), FLOAT(77.20797729492188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.684000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.409000396728516), FLOAT(2.4629993438720703), FLOAT(7.021999359130859), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-26.545997619628906), FLOAT(76.76797485351562), FLOAT(-0.0), INT(15), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.6419992446899414), INT(15), INT(0), INT(-1)])
    CallFunction("CHR_DISABLE", [INT(129)])
    CallFunction("CHR_DISABLE", [INT(176)])
    CallFunction("CHR_DISABLE", [INT(179)])
    CallFunction("CHR_DISABLE", [INT(153)])
    CallFunction("CHR_ENABLE", [INT(0)])
    CallFunction("DOF_ON", [FLOAT(4.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(40609), FLOAT(12.753997802734375), FLOAT(1.4839997291564941), FLOAT(6.368999481201172), FLOAT(62.93598937988281)])
    CallFunction("chr_face", [INT(105), '#L_7#G[4]#M[#30s2+3]#B_0#S_1'])
    CallFunction("wait", [FLOAT(1.0999999046325684)])
    CallFunction("camera_vibrate", [FLOAT(0.0299999937415123), FLOAT(0.0299999937415123), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(0), '<#L_7#G[3]#M_6#B_0#S_1>', INT(11), INT(40321), '<S5><C1>Ei! Qual é a ideia aqui?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40810), INT(0), FLOAT(1.6219396591186523)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40811), INT(2), FLOAT(1.3719396591186523)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40812), INT(3), FLOAT(1.5719399452209473)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40813), INT(6), FLOAT(1.471940040588379)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40814), INT(4), FLOAT(1.471940040588379)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40815), INT(10), FLOAT(1.471940040588379)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40816), INT(5), FLOAT(1.6919398307800293)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40817), INT(11), FLOAT(1.5019397735595703)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40818), INT(19), FLOAT(1.471940040588379)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40819), INT(12), FLOAT(1.4819397926330566)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40820), INT(149), FLOAT(1.6719398498535156)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.237998962402344), FLOAT(2.5639991760253906), FLOAT(7.217998504638672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(11.21500015258789), FLOAT(1.6719999313354492), FLOAT(7.399999618530273), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.243000030517578), FLOAT(2.5179996490478516), FLOAT(7.468999862670898), INT(15), INT(0), INT(-1)])
    CallFunction("EV_04_14_04_Genesis_Eff_On", [INT(0)])
    CallFunction("CHR_ENABLE", [INT(2)])
    CallFunction("CHR_ENABLE", [INT(3)])
    CallFunction("CHR_ENABLE", [INT(6)])
    CallFunction("CHR_ENABLE", [INT(4)])
    CallFunction("CHR_ENABLE", [INT(10)])
    CallFunction("CHR_ENABLE", [INT(5)])
    CallFunction("CHR_ENABLE", [INT(11)])
    CallFunction("CHR_ENABLE", [INT(19)])
    CallFunction("CHR_ENABLE", [INT(12)])
    CallFunction("CHR_ENABLE", [INT(149)])
    CallFunction("chr_set_pos", [INT(40609), FLOAT(12.87099838256836), FLOAT(1.4839997291564941), FLOAT(6.428998947143555), FLOAT(62.93598937988281)])
    CallFunction("map_reset_light_color", [FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(41521), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(40810), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(40811), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(40812), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("sound_play_se", [INT(41521), FLOAT(-12.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(40813), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(40814), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(40815), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("sound_play_se", [INT(41521), FLOAT(-12.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(40816), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(40817), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(40818), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(40819), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("sound_play_se", [INT(41521), FLOAT(-12.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(40820), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', INT(11), INT(40322), 'Van... Feri... Pessoal...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(13.914997100830078), FLOAT(2.4860000610351562), FLOAT(7.952999114990234), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.094993591308594), FLOAT(82.38400268554688), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1409997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(13.926998138427734), FLOAT(2.469999313354492), FLOAT(7.9029998779296875), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.055000305175781), FLOAT(88.50399780273438), FLOAT(-2.0), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("CHR_DISABLE", [INT(0)])
    CallFunction("CHR_DISABLE", [INT(3)])
    CallFunction("CHR_DISABLE", [INT(6)])
    CallFunction("CHR_DISABLE", [INT(10)])
    CallFunction("CHR_DISABLE", [INT(5)])
    CallFunction("CHR_DISABLE", [INT(11)])
    CallFunction("CHR_DISABLE", [INT(12)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40810), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40812), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40813), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40815), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40816), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40817), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(0)])
    CallFunction("CHR_HEAD_NO", [INT(2), FLOAT(1.1999998092651367), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(2), '<#L[1#100w7]#G[4]#M_6#B_0#S_1>', INT(11), INT(40323), '<C1>Agnès, não! Seja lá o que você for fazer,', INT(10), 'eu sou totalmente contra!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(13.884998321533203), FLOAT(2.783999443054199), FLOAT(7.993999481201172), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.944999694824219), FLOAT(39.10398864746094), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9249999523162842), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(13.861000061035156), FLOAT(2.7869997024536133), FLOAT(7.9739990234375), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.384998321533203), FLOAT(45.66400146484375), FLOAT(3.0), INT(15), INT(2), INT(-1)])
    CallFunction("CHR_ENABLE", [INT(3)])
    CallFunction("CHR_ENABLE", [INT(11)])
    CallFunction("CHR_DISABLE", [INT(19)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40812), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40817), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40818), INT(0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvKintyo3Teburi'])
    Command("Cmd_text_06", [INT(3), '<#L_7#G[3]#M_6#B_0#S_1>', INT(11), INT(40324), '<C1>Sua idiota apaixonada! Uma rejeição, e é', INT(10), 'assim que você reage?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#L_7#G[6]#M_6#B_0#S_1>', INT(11), INT(40325), '<C1>É só dobrar a aposta e seduzir o velhote todo dia', INT(10), 'até finalmente conquistar ele!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(14.70199966430664), FLOAT(2.6619997024536133), FLOAT(6.323999404907227), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.704999923706055), FLOAT(89.78399658203125), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.061999797821045), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.722999572753906), FLOAT(2.6409997940063477), FLOAT(6.290998458862305), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.98499870300293), FLOAT(86.42398071289062), FLOAT(-2.0), INT(15), INT(2), INT(-1)])
    CallFunction("CHR_DISABLE", [INT(2)])
    CallFunction("CHR_DISABLE", [INT(3)])
    CallFunction("CHR_DISABLE", [INT(4)])
    CallFunction("CHR_DISABLE", [INT(11)])
    CallFunction("CHR_DISABLE", [INT(149)])
    CallFunction("CHR_ENABLE", [INT(0)])
    CallFunction("CHR_ENABLE", [INT(6)])
    CallFunction("CHR_ENABLE", [INT(10)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40811), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40812), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40814), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40817), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40820), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40810), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40813), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40815), INT(1)])
    CallFunction("chr_look_dir", [INT(10), INT(0), INT(90), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(10), '<#L[17#220w110]#G[4#220w6]#M_6#B_0#S_1>', INT(11), INT(40326), '<C1>Tá falando sério?! Mas é verdade, Agnès.', INT(10), 'Quer você goste ou não, ele não pode te ignorar pra sempre!'])
    CallFunction("wait", [FLOAT(2.299999237060547)])
    CallFunction("chr_look_dir", [INT(10), INT(0), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#L_7#G[4]#M_6#B_0#S_1>', INT(11), INT(40327), '<C1>E também! Que diabos VOCÊ tá fazendo aqui,', INT(10), 'Nina?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(14.538997650146484), FLOAT(2.4130001068115234), FLOAT(6.694999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.784999847412109), FLOAT(43.78399658203125), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.169999599456787), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.2649993896484375), FLOAT(48.30400085449219), FLOAT(3.0), INT(12), INT(0), INT(-1)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvTemune'])
    CallFunction("CHR_DISABLE", [INT(0)])
    CallFunction("CHR_ENABLE", [INT(12)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40810), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(1)])
    Command("Cmd_text_06", [INT(6), '<#L_0#G[3]#M_2#B_0#S_1>', INT(11), INT(40328), '<C1>Mais importante... Como colegas e companheiras,', INT(10), 'nós não podemos simplesmente te abandonar!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(14.074996948242188), FLOAT(2.5269994735717773), FLOAT(7.559000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.185999870300293), FLOAT(75.42398071289062), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.867999792098999), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.062999725341797), FLOAT(2.5349998474121094), FLOAT(7.597999572753906), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.2669999599456787), FLOAT(69.260986328125), FLOAT(-3.0), INT(15), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1609997749328613), INT(15), INT(0), INT(-1)])
    CallFunction("CHR_DISABLE", [INT(12)])
    CallFunction("CHR_DISABLE", [INT(6)])
    CallFunction("CHR_DISABLE", [INT(10)])
    CallFunction("CHR_ENABLE", [INT(2)])
    CallFunction("CHR_ENABLE", [INT(4)])
    CallFunction("CHR_ENABLE", [INT(19)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40813), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40815), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40811), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40814), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40818), INT(1)])
    Command("Cmd_text_06", [INT(4), '<#L_7#G[4]#M_6#B_0#S_1>', INT(11), INT(40446), '<C1>É isso mesmo! Você me consolou durante os meus', INT(10), 'próprios perrengues, lembra?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#L_7#G[6]#M_6#B_0#S_1>', INT(11), INT(40329), '<C1>E Vovó! O que você tá tentando fazer', INT(10), 'aqui?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(14.64999771118164), FLOAT(3.0380001068115234), FLOAT(6.465999603271484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.013999938964844), FLOAT(41.02398681640625), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8799998760223389), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.654998779296875), FLOAT(3.0009994506835938), FLOAT(6.434000015258789), INT(12), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.72899627685547), FLOAT(43.52699279785156), FLOAT(5.0), INT(12), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.055999755859375), INT(12), INT(2), INT(-1)])
    CallFunction("CHR_DISABLE", [INT(2)])
    CallFunction("CHR_DISABLE", [INT(4)])
    CallFunction("CHR_DISABLE", [INT(19)])
    CallFunction("CHR_ENABLE", [INT(0)])
    CallFunction("CHR_ENABLE", [INT(5)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40811), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40814), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40818), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40810), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40816), INT(1)])
    Command("Cmd_text_06", [INT(5), '<#L_7#G[3]#M_2#B_0>', INT(11), INT(40330), '<C1>Mesmo que seja pelo futuro da humanidade,', INT(10), 'você vai mesmo impor tudo isso a uma garota só?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(9.902000427246094), FLOAT(1.5190000534057617), FLOAT(5.790998458862305), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.55099868774414), FLOAT(-87.62899780273438), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6979999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(16.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(9.906997680664062), FLOAT(1.495999813079834), FLOAT(5.804998397827148), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.750999450683594), FLOAT(-86.90899658203125), FLOAT(-5.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8829998970031738), INT(10), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(10), INT(0), INT(-1)])
    CallFunction("CHR_DISABLE", [INT(105)])
    CallFunction("CHR_DISABLE", [INT(0)])
    CallFunction("CHR_DISABLE", [INT(5)])
    CallFunction("CHR_ENABLE", [INT(140)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40809), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40810), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40816), INT(0)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-20.0), FLOAT(0.19999998807907104)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("map_set_light_color", [FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), FLOAT(0.0), INT(0), INT(-1)])
    CallFunction("chr_look_reset", [INT(140), FLOAT(1.5)])
    CallFunction("chr_look_dir", [INT(140), INT(-20), INT(-5), FLOAT(1.5)])
    Command("Cmd_text_06", [INT(140), '<#L[#30s1]#G[#30s445]#g[#30s445]#M[#30s2]#B_0>', INT(11), INT(40331), '<C1>...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(11.409000396728516), FLOAT(1.434000015258789), FLOAT(1.6329998970031738), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.625999450683594), FLOAT(178.4239501953125), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8899998664855957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(16.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(11.375999450683594), FLOAT(1.4069995880126953), FLOAT(1.5980000495910645), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.265998840332031), FLOAT(179.38397216796875), FLOAT(2.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0419998168945312), INT(10), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(10), INT(0), INT(-1)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("CHR_DISABLE", [INT(140)])
    CallFunction("CHR_ENABLE", [INT(129)])
    CallFunction("CHR_ENABLE", [INT(153)])
    CallFunction("chr_look_reset", [INT(129), FLOAT(0.8999998569488525)])
    CallFunction("chr_look_dir", [INT(129), INT(-5), INT(0), FLOAT(0.8999998569488525)])
    CallFunction("chr_set_display_name", [INT(129), 'Donzela de Branco'])
    Command("Cmd_text_06", [INT(129), '<#E[9]#M_A#B_0>', INT(11), INT(40332), 'É uma pena, Judith... Eu realmente esperava te contar', INT(10), 'do jeito certo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_unregister_monitor_chr", [INT(40820), INT(149), INT(0)])
    CallFunction("chr_unregister_monitor_chr", [INT(40816), INT(5), INT(0)])
    CallFunction("chr_set_pos", [INT(40816), FLOAT(14.841999053955078), FLOAT(1.747999668121338), FLOAT(5.98699951171875), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40820), FLOAT(14.953998565673828), FLOAT(2.0239992141723633), FLOAT(5.812999725341797), FLOAT(242.93597412109375)])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("CHR_ENABLE", [INT(17)])
    CallFunction("CHR_ENABLE", [INT(18)])
    CallFunction("CHR_ENABLE", [INT(173)])
    CallFunction("CHR_ENABLE", [INT(24)])
    CallFunction("CHR_ENABLE", [INT(23)])
    CallFunction("CHR_ENABLE", [INT(20)])
    CallFunction("CHR_ENABLE", [INT(22)])
    CallFunction("CHR_ENABLE", [INT(169)])
    CallFunction("CHR_ENABLE", [INT(63)])
    CallFunction("CHR_ENABLE", [INT(21)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40821), INT(17), FLOAT(1.53193998336792)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40822), INT(18), FLOAT(1.4319396018981934)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40823), INT(173), FLOAT(1.3019399642944336)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40824), INT(24), FLOAT(1.6219396591186523)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40825), INT(23), FLOAT(1.6219396591186523)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40832), INT(169), FLOAT(1.3719396591186523)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40833), INT(63), FLOAT(1.471940040588379)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40834), INT(21), FLOAT(1.391939640045166)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-10.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(14.289997100830078), FLOAT(1.9039998054504395), FLOAT(7.112998962402344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.30999755859375), FLOAT(85.50497436523438), FLOAT(0.7099997997283936), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.771999359130859), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.619998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.268997192382812), FLOAT(1.9059996604919434), FLOAT(7.33799934387207), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.509994506835938), FLOAT(82.50497436523438), FLOAT(0.7099997997283936), INT(15), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("EV_04_14_04_Genesis_Eff_On", [INT(1)])
    CallFunction("CHR_DISABLE", [INT(129)])
    CallFunction("CHR_DISABLE", [INT(153)])
    CallFunction("CHR_ENABLE", [INT(105)])
    CallFunction("CHR_ENABLE", [INT(0)])
    CallFunction("CHR_ENABLE", [INT(6)])
    CallFunction("CHR_ENABLE", [INT(2)])
    CallFunction("CHR_ENABLE", [INT(10)])
    CallFunction("CHR_ENABLE", [INT(4)])
    CallFunction("CHR_ENABLE", [INT(19)])
    CallFunction("CHR_ENABLE", [INT(12)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40809), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40810), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40813), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40815), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40814), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40811), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40818), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(1)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40816), INT(20), FLOAT(1.5719399452209473)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40820), INT(22), FLOAT(1.651939868927002)])
    CallFunction("sound_play_se", [INT(41521), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(40821), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_set_alpha", [INT(40822), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_set_alpha", [INT(40823), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_set_alpha", [INT(40824), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_set_alpha", [INT(40825), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_set_alpha", [INT(40832), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("sound_play_se", [INT(41521), FLOAT(-12.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(40833), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_set_alpha", [INT(40834), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_set_alpha", [INT(40816), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_set_alpha", [INT(40820), INT(1), FLOAT(0.2999999523162842), INT(0)])
    Command("Cmd_text_06", [INT(19), '<#E_6#M_6#B_0>', INT(11), INT(40333), '<C1>Consegui conectar os outros! Agnès!', INT(10), 'Você precisa repensar isso!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#L_7#G[4]#M_6#B_0>', INT(11), INT(40334), '<C1>É, sério, Aggie! Dá pra ver que você tá prestes', INT(10), 'a fazer uma loucura!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-20.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(13.976997375488281), FLOAT(1.8550000190734863), FLOAT(7.72599983215332), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.80999755859375), FLOAT(27.344993591308594), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3909997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.030998229980469), FLOAT(1.8919997215270996), FLOAT(7.663999557495117), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.289997100830078), FLOAT(31.50499725341797), FLOAT(2.0), INT(15), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("EV_04_14_04_Genesis_Eff_On", [INT(0)])
    CallFunction("CHR_DISABLE", [INT(105)])
    CallFunction("CHR_DISABLE", [INT(0)])
    CallFunction("CHR_DISABLE", [INT(2)])
    CallFunction("CHR_DISABLE", [INT(6)])
    CallFunction("CHR_DISABLE", [INT(4)])
    CallFunction("CHR_DISABLE", [INT(10)])
    CallFunction("CHR_DISABLE", [INT(19)])
    CallFunction("CHR_DISABLE", [INT(12)])
    CallFunction("CHR_DISABLE", [INT(24)])
    CallFunction("CHR_DISABLE", [INT(20)])
    CallFunction("CHR_DISABLE", [INT(22)])
    CallFunction("CHR_DISABLE", [INT(169)])
    CallFunction("CHR_DISABLE", [INT(63)])
    CallFunction("CHR_DISABLE", [INT(21)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40809), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40810), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40813), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40815), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40814), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40811), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40818), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40824), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40816), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40820), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40832), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40833), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40834), INT(0)])
    CallFunction("map_reset_light_color", [FLOAT(0.0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(173), '<#E_8#M_2#B_0>', INT(11), INT(40335), '<C1>Isso envolve mudar todo o seu ser?!', INT(10), 'Tipo quando eu fui transformada na Carmine Altera?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#L_7#G[3]#M_2#B_0>', INT(11), INT(40336), '<C1>Só que nesse caso, seria irreversível, não seria?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(14.522998809814453), FLOAT(2.0819997787475586), FLOAT(6.681999206542969), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.189998626708984), FLOAT(100.864990234375), FLOAT(-4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9199998378753662), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.530998229980469), FLOAT(2.071000099182129), FLOAT(6.709999084472656), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.14999771118164), FLOAT(92.26498413085938), FLOAT(-4.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0729999542236328), INT(10), INT(0), INT(-1)])
    CallFunction("CHR_DISABLE", [INT(17)])
    CallFunction("CHR_DISABLE", [INT(18)])
    CallFunction("CHR_DISABLE", [INT(173)])
    CallFunction("CHR_DISABLE", [INT(23)])
    CallFunction("CHR_ENABLE", [INT(169)])
    CallFunction("CHR_ENABLE", [INT(21)])
    CallFunction("CHR_ENABLE", [INT(12)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40821), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40822), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40823), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40825), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40832), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40834), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(1)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvHuan'])
    Command("Cmd_text_06", [INT(169), '<#L_7#G[7#50w4]#M_6#B_0#S_1>', INT(11), INT(40337), '<C1>Por favor, reconsidere, Agnès! Deve haver outro', INT(10), 'jeito... Tem que haver!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(14.073997497558594), FLOAT(2.868999481201172), FLOAT(7.592998504638672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.729999542236328), FLOAT(44.50498962402344), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8519999980926514), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.073997497558594), FLOAT(2.86199951171875), FLOAT(7.566999435424805), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.369998931884766), FLOAT(52.22499084472656), FLOAT(1.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0309996604919434), INT(10), INT(0), INT(-1)])
    CallFunction("CHR_ENABLE", [INT(105)])
    CallFunction("CHR_ENABLE", [INT(3)])
    CallFunction("CHR_ENABLE", [INT(4)])
    CallFunction("CHR_ENABLE", [INT(11)])
    CallFunction("CHR_DISABLE", [INT(169)])
    CallFunction("CHR_DISABLE", [INT(21)])
    CallFunction("CHR_DISABLE", [INT(12)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40809), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40812), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40814), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40817), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40832), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40834), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(0)])
    CallFunction("chr_face", [INT(1), '#E[Q]#M_A#B_0'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(11), '<#L_7#G[6]#M_6#B_0#S_1>', INT(11), INT(40338), '<C1>Essa não é você, Agnès! Pense em todas as', INT(10), 'dificuldades que superou com eles até agora!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(14.764999389648438), FLOAT(2.300999641418457), FLOAT(6.275999069213867), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.269998550415039), FLOAT(83.10498046875), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8859999179840088), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.762996673583984), FLOAT(2.2779998779296875), FLOAT(6.292999267578125), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.689998626708984), FLOAT(76.46499633789062), FLOAT(-3.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0859999656677246), INT(10), INT(0), INT(-1)])
    CallFunction("CHR_DISABLE", [INT(105)])
    CallFunction("CHR_DISABLE", [INT(3)])
    CallFunction("CHR_DISABLE", [INT(4)])
    CallFunction("CHR_DISABLE", [INT(11)])
    CallFunction("CHR_ENABLE", [INT(12)])
    CallFunction("CHR_ENABLE", [INT(149)])
    CallFunction("CHR_ENABLE", [INT(21)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40809), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40812), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40814), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40817), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40820), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40834), INT(1)])
    CallFunction("chr_set_flag", [INT(1), INT(16)])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvUdegumiF'])
    CallFunction("sound_stop_bgm", [INT(11), INT(0)])
    Command("Cmd_text_06", [INT(12), '<#E[1#100w2[autoE2]]#M_0#B_0>', INT(11), INT(40339), '<C1>É verdade. A Arkride Solutions não seria a', INT(10), 'mesma sem você por aqui.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(12.440998077392578), FLOAT(1.4069995880126953), FLOAT(6.197999954223633), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.880996704101562), FLOAT(-163.6300048828125), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6079998016357422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.451000213623047), FLOAT(1.4029998779296875), FLOAT(6.215999603271484), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.880996704101562), FLOAT(-163.6300048828125), FLOAT(5.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7699999809265137), INT(10), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("EV_04_14_04_Genesis_Eff_On", [INT(1)])
    CallFunction("CHR_ENABLE", [INT(129)])
    CallFunction("CHR_ENABLE", [INT(153)])
    CallFunction("CHR_ENABLE", [INT(179)])
    CallFunction("CHR_DISABLE", [INT(12)])
    CallFunction("CHR_DISABLE", [INT(149)])
    CallFunction("CHR_DISABLE", [INT(21)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40820), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40834), INT(0)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-10.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(4), '#L_7#G[4]#M_2#B_0'])
    CallFunction("chr_set_rim_power", [INT(1), INT(11), INT(0), INT(3), INT(0), INT(0)])
    CallFunction("map_set_light_color", [FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), FLOAT(0.0), INT(0), INT(-1)])
    CallFunction("chr_start_eye_dart", [INT(1), FLOAT(0.00014999997802078724), FLOAT(4.999998782295734e-05), FLOAT(0.1499999761581421), FLOAT(0.18000000715255737)])
    CallFunction("effect_play", [INT(65535), INT(3019), INT(514), INT(0), INT(1), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(514), INT(1), FLOAT(0.0009999996982514858), FLOAT(-0.010999999940395355), FLOAT(-0.0004999998491257429), FLOAT(0.0), FLOAT(20.0), FLOAT(0.0), INT(1), INT(1), INT(1), 'Left_eye', or1(INT(256), INT(3))])
    CallFunction("effect_set_alpha", [INT(65535), INT(514), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(514), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.5), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3019), INT(515), INT(0), INT(1), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(515), INT(1), FLOAT(-0.0009999996982514858), FLOAT(-0.010999999940395355), FLOAT(0.0), FLOAT(0.0), FLOAT(157.5), FLOAT(0.0), INT(1), INT(1), INT(1), 'Right_eye', or1(INT(256), INT(3))])
    CallFunction("effect_set_alpha", [INT(65535), INT(515), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(515), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.5), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(514), FLOAT(0.5999999046325684), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(515), FLOAT(0.5999999046325684), FLOAT(3.0), INT(0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    Command("Cmd_text_08", [INT(65535), INT(19), INT(13), INT(16), INT(11), INT(40340), '<C4>Um minuto para o Grande Reset.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    CallFunction("chr_face", [INT(12), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E[#20s9]#M_A#B_0'])
    CallFunction("chr_look_dir", [INT(1), INT(-20), INT(0), FLOAT(1.299999713897705)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEv09163', FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("SOUND_PLAY_BGM", [INT(1021), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(12.474998474121094), FLOAT(1.3379998207092285), FLOAT(6.24799919128418), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.069999694824219), FLOAT(89.7449951171875), FLOAT(-5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7189998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.48299789428711), FLOAT(1.3379998207092285), FLOAT(6.215000152587891), INT(20), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.54999542236328), FLOAT(76.38497924804688), FLOAT(-5.0), INT(20), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7879996299743652), INT(20), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("CHR_DISABLE", [INT(129)])
    CallFunction("CHR_DISABLE", [INT(153)])
    CallFunction("CHR_DISABLE", [INT(179)])
    CallFunction("CHR_ENABLE", [INT(105)])
    CallFunction("CHR_ENABLE", [INT(0)])
    CallFunction("CHR_ENABLE", [INT(6)])
    CallFunction("CHR_ENABLE", [INT(4)])
    CallFunction("CHR_ENABLE", [INT(10)])
    CallFunction("CHR_ENABLE", [INT(19)])
    CallFunction("CHR_ENABLE", [INT(12)])
    CallFunction("CHR_ENABLE", [INT(17)])
    CallFunction("CHR_ENABLE", [INT(20)])
    CallFunction("CHR_ENABLE", [INT(22)])
    CallFunction("CHR_ENABLE", [INT(169)])
    CallFunction("CHR_ENABLE", [INT(63)])
    CallFunction("CHR_ENABLE", [INT(21)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40809), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40810), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40813), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40814), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40815), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40818), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40821), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40816), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40820), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40832), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40833), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40834), INT(1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-6.0), FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(1), INT(15), INT(14), '<#E[9]#M_0#B_0>', INT(11), INT(40341), '<W800>Obrigada... Mas me desculpem. Feri. Quatre.', INT(10), 'Nadia, Swin e Lapis.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(12.453998565673828), FLOAT(1.3319997787475586), FLOAT(6.2220001220703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.8849999904632568), FLOAT(161.16497802734375), FLOAT(7.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8650000095367432), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.79999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.475997924804688), FLOAT(1.3409996032714844), FLOAT(6.226999282836914), INT(25), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.2749996185302734), FLOAT(165.80499267578125), FLOAT(3.0), INT(25), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7049999237060547), INT(25), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.29999542236328), INT(25), INT(0), INT(-1)])
    CallFunction("CHR_ENABLE", [INT(9)])
    CallFunction("CHR_ENABLE", [INT(153)])
    CallFunction("CHR_DISABLE", [INT(105)])
    CallFunction("CHR_DISABLE", [INT(0)])
    CallFunction("CHR_DISABLE", [INT(6)])
    CallFunction("CHR_DISABLE", [INT(4)])
    CallFunction("CHR_DISABLE", [INT(10)])
    CallFunction("CHR_DISABLE", [INT(19)])
    CallFunction("CHR_DISABLE", [INT(12)])
    CallFunction("CHR_DISABLE", [INT(17)])
    CallFunction("CHR_DISABLE", [INT(20)])
    CallFunction("CHR_DISABLE", [INT(22)])
    CallFunction("CHR_DISABLE", [INT(169)])
    CallFunction("CHR_DISABLE", [INT(63)])
    CallFunction("CHR_DISABLE", [INT(21)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40809), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40810), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40813), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40814), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40815), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40818), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40821), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40816), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40820), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40832), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40833), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40834), INT(0)])
    CallFunction("chr_attach_set_alpha", [INT(1), INT(0), FLOAT(0.0), INT(0), INT(0)])
    Command("Cmd_text_06", [INT(1), INT(15), INT(14), '<#E[9]#M_0#B_0>', INT(11), INT(40342), '<W800>Eu não sei como me desculpar... Com Van e Renne.', INT(10), 'Com Aaron, Risette e Judith.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), INT(15), INT(14), '<#E[9]#M_0#B_0>', INT(11), INT(40343), '<W800>E também para Elaine, Bergard e Shizuna... por toda', INT(10), 'a preocupação que causei guardando isso pra mim.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_unregister_monitor_chr", [INT(40816), INT(20), INT(0)])
    CallFunction("chr_unregister_monitor_chr", [INT(40820), INT(22), INT(0)])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(12.445999145507812), FLOAT(1.4079999923706055), FLOAT(6.23699951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(24.68999481201172), FLOAT(-137.375), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.628000020980835), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(16.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7049999237060547), INT(10), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(10), INT(0), INT(-1)])
    CallFunction("chr_attach_set_alpha", [INT(1), INT(0), FLOAT(0.7999999523162842), INT(0), INT(0)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.2999999523162842)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("EV_04_14_04_Genesis_Eff_On", [INT(0)])
    CallFunction("CHR_DISABLE", [INT(9)])
    CallFunction("CHR_DISABLE", [INT(153)])
    CallFunction("CHR_ENABLE", [INT(5)])
    CallFunction("CHR_ENABLE", [INT(149)])
    CallFunction("chr_set_pos", [INT(40609), FLOAT(13.095996856689453), FLOAT(1.4839997291564941), FLOAT(6.543998718261719), FLOAT(62.93598937988281)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40816), INT(5), FLOAT(1.6919398307800293)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40820), INT(149), FLOAT(1.6719398498535156)])
    CallFunction("chr_set_pos", [INT(40816), FLOAT(14.64699935913086), FLOAT(3.0380001068115234), FLOAT(6.451999664306641), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40820), FLOAT(13.747997283935547), FLOAT(2.6359996795654297), FLOAT(8.254997253417969), FLOAT(242.93597412109375)])
    CallFunction("chr_look_chr", [INT(1), INT(40809), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(1), INT(0), INT(0), FLOAT(1.0999999046325684)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(1), INT(15), INT(14), '<#E[#20s8#330wG]#M_0#B_0>', INT(11), INT(40344), '<W800>Eu sou mesmo uma péssima funcionária.', INT(10), 'Vocês vão ter que me demitir por isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(14.491996765136719), FLOAT(2.758999824523926), FLOAT(6.7519989013671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.59000015258789), FLOAT(75.06500244140625), FLOAT(-4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7309999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.493999481201172), FLOAT(2.741999626159668), FLOAT(6.7519989013671875), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.59000015258789), FLOAT(75.10397338867188), FLOAT(-4.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9619998931884766), INT(15), INT(2), INT(-1)])
    CallFunction("CHR_DISABLE", [INT(9)])
    CallFunction("CHR_DISABLE", [INT(129)])
    CallFunction("CHR_DISABLE", [INT(153)])
    CallFunction("CHR_DISABLE", [INT(176)])
    CallFunction("CHR_DISABLE", [INT(179)])
    CallFunction("CHR_DISABLE", [INT(140)])
    CallFunction("CHR_ENABLE", [INT(105)])
    CallFunction("CHR_ENABLE", [INT(0)])
    CallFunction("CHR_ENABLE", [INT(10)])
    CallFunction("CHR_ENABLE", [INT(6)])
    CallFunction("CHR_ENABLE", [INT(5)])
    CallFunction("CHR_ENABLE", [INT(149)])
    CallFunction("map_reset_light_color", [FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40809), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40810), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40815), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40813), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40816), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40820), INT(0)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-20.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_pos", [INT(40609), FLOAT(12.753997802734375), FLOAT(1.4839997291564941), FLOAT(6.368999481201172), FLOAT(62.93598937988281)])
    CallFunction("chr_look_dir", [INT(0), INT(-22), INT(0), FLOAT(1.299999713897705)])
    CallFunction("camera_vibrate", [FLOAT(0.009999997913837433), FLOAT(0.009999997913837433), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(0), INT(15), INT(14), '<#L[1#340w7]#G[6]#M_6#B_0#S_1>', INT(11), INT(40345), '<C1><S5>Demitir funcionários é uma decisão do chefe!', INT(10), 'VOCÊ não dá palpite!'])
    CallFunction("wait", [FLOAT(2.8999996185302734)])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), INT(15), INT(14), '<#L_7#G[4]#M_6#B_0#S_1>', INT(11), INT(40346), '<C1>E não pense que eu não percebi... por que você', INT(10), 'veio com seu uniforme escolar dois dias atrás!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(14.490997314453125), FLOAT(2.5260000228881836), FLOAT(6.640998840332031), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-26.709999084472656), FLOAT(82.4639892578125), FLOAT(-7.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.046999931335449), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.163999557495117), INT(10), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(21.899993896484375), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("EV_04_14_04_Genesis_Eff_On", [INT(1)])
    CallFunction("CHR_ENABLE", [INT(4)])
    CallFunction("CHR_ENABLE", [INT(11)])
    CallFunction("CHR_ENABLE", [INT(19)])
    CallFunction("CHR_ENABLE", [INT(12)])
    CallFunction("CHR_ENABLE", [INT(17)])
    CallFunction("CHR_ENABLE", [INT(169)])
    CallFunction("CHR_ENABLE", [INT(21)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40814), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40817), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40818), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40821), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40832), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40834), INT(1)])
    CallFunction("map_set_light_color", [FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), FLOAT(0.0), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(-10.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(0), INT(15), INT(14), '<#L_7#G[6]#M_6#B_0>', INT(11), INT(40347), '<C1>Foi de propósito, pra ser mais fácil te rejeitar!<w2000>', INT(10), '<S5>Pra que nada pudesse te impedir de', INT(10), 'aguentar essa barra!'])
    CallFunction("wait", [FLOAT(2.799999237060547)])
    CallFunction("camera_vibrate", [FLOAT(0.019999995827674866), FLOAT(0.019999995827674866), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-6.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.426998138427734), FLOAT(1.3889999389648438), FLOAT(6.173999786376953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(12.506999969482422), FLOAT(1.5639996528625488), FLOAT(7.038999557495117), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(12.458999633789062), FLOAT(1.5299997329711914), FLOAT(6.9720001220703125), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("CHR_ENABLE", [INT(9)])
    CallFunction("CHR_ENABLE", [INT(129)])
    CallFunction("CHR_ENABLE", [INT(153)])
    CallFunction("CHR_ENABLE", [INT(179)])
    CallFunction("CHR_DISABLE", [INT(105)])
    CallFunction("CHR_DISABLE", [INT(0)])
    CallFunction("CHR_DISABLE", [INT(10)])
    CallFunction("CHR_DISABLE", [INT(6)])
    CallFunction("CHR_DISABLE", [INT(5)])
    CallFunction("CHR_DISABLE", [INT(4)])
    CallFunction("CHR_DISABLE", [INT(11)])
    CallFunction("CHR_DISABLE", [INT(19)])
    CallFunction("CHR_DISABLE", [INT(12)])
    CallFunction("CHR_DISABLE", [INT(17)])
    CallFunction("CHR_DISABLE", [INT(169)])
    CallFunction("CHR_DISABLE", [INT(21)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40809), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40810), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40815), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40813), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40816), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40814), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40817), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40818), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40821), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40832), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40834), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(512), INT(0), FLOAT(2.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(513), INT(0), FLOAT(2.0), INT(0)])
    CallFunction("chr_set_pos", [INT(40609), FLOAT(13.095996856689453), FLOAT(1.4839997291564941), FLOAT(6.543998718261719), FLOAT(62.93598937988281)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3021), INT(516), INT(1), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(516), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(516), INT(1), FLOAT(3.0), INT(0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEv09161', FLOAT(0.5999999046325684), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(1), INT(15), INT(14), '<#E[G]#M_0#B_0>', INT(11), INT(40348), '<W800>Ahaha... Culpada. Parece que eu realmente', INT(10), 'fiquei mais sorrateira.'])
    CallFunction("wait", [FLOAT(4.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.413997650146484), FLOAT(1.4049997329711914), FLOAT(6.184999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(27.940994262695312), FLOAT(-118.0999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.622999906539917), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(10), INT(0), INT(-1)])
    CallFunction("EV_04_14_04_Genesis_Eff_On", [INT(0)])
    CallFunction("CHR_DISABLE", [INT(9)])
    CallFunction("CHR_DISABLE", [INT(129)])
    CallFunction("CHR_DISABLE", [INT(153)])
    CallFunction("CHR_DISABLE", [INT(179)])
    CallFunction("CHR_ENABLE", [INT(140)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEv09164', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), FLOAT(0.6999998092651367)])
    CallFunction("fade_out", [FLOAT(0.6999998092651367), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_ENABLE", [INT(105)])
    CallFunction("CHR_ENABLE", [INT(0)])
    CallFunction("CHR_ENABLE", [INT(2)])
    CallFunction("CHR_ENABLE", [INT(3)])
    CallFunction("CHR_ENABLE", [INT(6)])
    CallFunction("CHR_ENABLE", [INT(4)])
    CallFunction("CHR_ENABLE", [INT(10)])
    CallFunction("CHR_ENABLE", [INT(5)])
    CallFunction("CHR_ENABLE", [INT(11)])
    CallFunction("CHR_ENABLE", [INT(19)])
    CallFunction("CHR_ENABLE", [INT(12)])
    CallFunction("CHR_ENABLE", [INT(149)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvKintyoLoop', INT(0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvKintyoLoop', INT(0)])
    Command("SetAnimation", [INT(105), INT(2), 'AniEvDeskBanLoop', INT(0)])
    CallFunction("chr_start_eye_dart", [INT(0), FLOAT(0.00014999997802078724), FLOAT(4.999998782295734e-05), FLOAT(0.04999999701976776), FLOAT(0.07999998331069946)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.4679999351501465), FLOAT(8.0), FLOAT(-311.9139404296875), FLOAT(20.930999755859375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(0.622999906539917), FLOAT(8.0), FLOAT(-311.4229736328125), FLOAT(338.4239501953125)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(1.0479998588562012), FLOAT(8.0), FLOAT(-312.06298828125), FLOAT(322.2529296875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(0.5879998207092285), FLOAT(8.0), FLOAT(-312.1300048828125), FLOAT(344.0789794921875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-1.6640000343322754), FLOAT(8.0), FLOAT(-312.656982421875), FLOAT(27.28699493408203)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.47699999809265137), FLOAT(8.0), FLOAT(-312.3079833984375), FLOAT(10.958999633789062)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-0.8259999752044678), FLOAT(8.0), FLOAT(-312.5279541015625), FLOAT(26.203994750976562)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(0.309999942779541), FLOAT(8.0), FLOAT(-312.6219482421875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-1.7769999504089355), FLOAT(8.0), FLOAT(-312.12890625), FLOAT(41.90199279785156)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-1.044999599456787), FLOAT(8.0), FLOAT(-312.06494140625), FLOAT(28.277000427246094)])
    CallFunction("chr_set_pos", [INT(105), FLOAT(0.0), FLOAT(8.0), FLOAT(-311.7879638671875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(149), FLOAT(1.7170000076293945), FLOAT(8.0), FLOAT(-312.5029296875), FLOAT(310.0009765625)])
    CallFunction("chr_set_pos", [INT(40609), FLOAT(12.753997802734375), FLOAT(1.4839997291564941), FLOAT(6.368999481201172), FLOAT(62.93598937988281)])
    CallFunction("map_reset_light_color", [FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("map_set_color", [FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("map_change_env", [INT(6)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(0.0059999991208314896), FLOAT(8.891998291015625), FLOAT(-310.9959716796875), INT(0)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(0.0059999991208314896), FLOAT(8.891998291015625), FLOAT(-310.9959716796875), INT(0)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(0.0059999991208314896), FLOAT(8.891998291015625), FLOAT(-310.9959716796875), INT(0)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(0.0059999991208314896), FLOAT(8.891998291015625), FLOAT(-310.9959716796875), INT(0)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(0.0059999991208314896), FLOAT(8.891998291015625), FLOAT(-310.9959716796875), INT(0)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(0.0059999991208314896), FLOAT(8.891998291015625), FLOAT(-310.9959716796875), INT(0)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(0.0059999991208314896), FLOAT(8.891998291015625), FLOAT(-310.9959716796875), INT(0)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(0.0059999991208314896), FLOAT(8.891998291015625), FLOAT(-310.9959716796875), INT(0)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(0.0059999991208314896), FLOAT(8.891998291015625), FLOAT(-310.9959716796875), INT(0)])
    CallFunction("chr_look_pos", [INT(12), FLOAT(0.0059999991208314896), FLOAT(8.891998291015625), FLOAT(-310.9959716796875), INT(0)])
    CallFunction("chr_look_pos", [INT(105), FLOAT(0.0059999991208314896), FLOAT(8.891998291015625), FLOAT(-310.9959716796875), INT(0)])
    CallFunction("chr_look_pos", [INT(149), FLOAT(0.0059999991208314896), FLOAT(8.891998291015625), FLOAT(-310.9959716796875), INT(0)])
    CallFunction("chr_face", [INT(0), '#L_7#G[3]#M[8+3]#B_0#S_1'])
    CallFunction("camera_lookat", [FLOAT(-0.5709998607635498), FLOAT(9.48699951171875), FLOAT(-311.576904296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.0209999084472656), FLOAT(-76.66000366210938), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6869997978210449), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.5679998397827148), FLOAT(9.481998443603516), FLOAT(-311.56689453125), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.2609996795654297), FLOAT(-75.94000244140625), FLOAT(-6.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7719998359680176), INT(10), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("effect_stop", [INT(65535), INT(512), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(513), INT(0), FLOAT(0.0)])
    CallFunction("CHR_SHOW", [INT(0)])
    CallFunction("CHR_SHOW", [INT(2)])
    CallFunction("CHR_SHOW", [INT(3)])
    CallFunction("CHR_SHOW", [INT(4)])
    CallFunction("CHR_SHOW", [INT(5)])
    CallFunction("CHR_SHOW", [INT(6)])
    CallFunction("CHR_SHOW", [INT(10)])
    CallFunction("CHR_SHOW", [INT(11)])
    CallFunction("CHR_SHOW", [INT(12)])
    CallFunction("CHR_SHOW", [INT(19)])
    CallFunction("CHR_SHOW", [INT(149)])
    CallFunction("CHR_DISABLE", [INT(9)])
    CallFunction("CHR_DISABLE", [INT(129)])
    CallFunction("CHR_DISABLE", [INT(153)])
    CallFunction("CHR_DISABLE", [INT(176)])
    CallFunction("CHR_DISABLE", [INT(179)])
    CallFunction("CHR_DISABLE", [INT(140)])
    CallFunction("CHR_DISABLE", [INT(150)])
    CallFunction("CHR_DISABLE", [INT(167)])
    CallFunction("chr_face", [INT(0), '#L_7#G[6]#M_6#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("fade_in", [FLOAT(0.6999998092651367), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    Command("Cmd_text_08", [INT(65535), INT(19), INT(13), INT(16), INT(11), INT(40349), '<C4>Grande Reset em T-menos 30 segundos. 29...'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(0), INT(20), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(0), '#L_7#G[1]#M_2#B_0#S_1'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.5439999103546143), FLOAT(9.4219970703125), FLOAT(-311.64892578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.97899627685547), FLOAT(-158.8599853515625), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.741999626159668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.4859999418258667), FLOAT(9.342998504638672), FLOAT(-311.6968994140625), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.258995056152344), FLOAT(-160.4599609375), FLOAT(5.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0229997634887695), INT(10), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("CHR_SHOW", [INT(105)])
    Command("Cmd_system_03", [INT(65535), INT(246), 'sound.PlayVoiceCountdownLaegjarn1', FLOAT(-7.0), FLOAT(3.299999237060547)])
    CallFunction("chr_face", [INT(0), '#L_7#G[6]#M[F]#B_0#S_1'])
    Command("Cmd_text_06", [INT(0), INT(15), INT(14), '<#L_7#G[6]#M[F]#B_0#S_1>', INT(11), INT(40353), 'Grgh, já chega! Para com essa palhaçada,', INT(10), 'droga!'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(0), '#L[117]#G[6]#M_2#B_0#S_1'])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvKintyoTeburi'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(0.6999998092651367), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_ERASE", [INT(0)])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("CHR_ERASE", [INT(3)])
    CallFunction("CHR_ERASE", [INT(4)])
    CallFunction("CHR_ERASE", [INT(5)])
    CallFunction("CHR_ERASE", [INT(6)])
    CallFunction("CHR_ERASE", [INT(10)])
    CallFunction("CHR_ERASE", [INT(11)])
    CallFunction("CHR_ERASE", [INT(12)])
    CallFunction("CHR_ERASE", [INT(19)])
    CallFunction("CHR_ERASE", [INT(105)])
    CallFunction("CHR_ERASE", [INT(149)])
    CallFunction("chr_look_reset", [INT(0), INT(0)])
    CallFunction("chr_look_reset", [INT(2), INT(0)])
    CallFunction("chr_look_reset", [INT(3), INT(0)])
    CallFunction("chr_look_reset", [INT(4), INT(0)])
    CallFunction("chr_look_reset", [INT(5), INT(0)])
    CallFunction("chr_look_reset", [INT(6), INT(0)])
    CallFunction("chr_look_reset", [INT(10), INT(0)])
    CallFunction("chr_look_reset", [INT(11), INT(0)])
    CallFunction("chr_look_reset", [INT(12), INT(0)])
    CallFunction("chr_look_reset", [INT(19), INT(0)])
    CallFunction("chr_look_reset", [INT(105), INT(0)])
    CallFunction("chr_look_reset", [INT(149), INT(0)])
    Command("SetAnimation", [INT(105), INT(2), 'AniWait', INT(0)])
    CallFunction("EV_04_14_04_Genesis_Eff_On", [INT(1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(0.0), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(0.0), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(0.0), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(0.0), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-0.0), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.0), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-0.0), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(0.0), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-0.0), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-0.0), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(105), FLOAT(0.0), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(149), FLOAT(0.0), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0)])
    CallFunction("map_set_light_color", [FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), FLOAT(0.0), INT(0), INT(-1)])
    CallFunction("map_set_color", [FLOAT(0.753000020980835), FLOAT(0.753000020980835), FLOAT(0.753000020980835), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("map_change_env", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(12.762996673583984), FLOAT(1.5029997825622559), FLOAT(6.355998992919922), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.698997497558594), FLOAT(30.37999725341797), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7669999599456787), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.399993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_DISABLE", [INT(0)])
    CallFunction("CHR_DISABLE", [INT(2)])
    CallFunction("CHR_DISABLE", [INT(3)])
    CallFunction("CHR_DISABLE", [INT(6)])
    CallFunction("CHR_DISABLE", [INT(4)])
    CallFunction("CHR_DISABLE", [INT(10)])
    CallFunction("CHR_DISABLE", [INT(5)])
    CallFunction("CHR_DISABLE", [INT(11)])
    CallFunction("CHR_DISABLE", [INT(12)])
    CallFunction("CHR_DISABLE", [INT(149)])
    CallFunction("CHR_ENABLE", [INT(17)])
    CallFunction("CHR_ENABLE", [INT(18)])
    CallFunction("CHR_ENABLE", [INT(173)])
    CallFunction("CHR_ENABLE", [INT(24)])
    CallFunction("CHR_ENABLE", [INT(23)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40809), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40818), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40821), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40822), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40823), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40824), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40825), INT(1)])
    CallFunction("chr_detach_obj", [INT(1), INT(0)])
    CallFunction("chr_attach_release_obj", [INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(12.715999603271484), FLOAT(1.429999828338623), FLOAT(6.3639984130859375), INT(3), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.0989990234375), FLOAT(27.779998779296875), FLOAT(7.0), INT(3), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0779995918273926), INT(3), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(3), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(1), '#L[#30s1]#G[#30s5]#M_A#B_0'])
    CallFunction("chr_look_dir", [INT(1), INT(-40), INT(0), FLOAT(1.5)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), FLOAT(0.6999998092651367)])
    CallFunction("sound_play_se", [INT(41620), FLOAT(-3.0), INT(1), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(0.6999998092651367), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_move_to", [INT(40609), FLOAT(12.472000122070312), FLOAT(1.2529997825622559), FLOAT(6.229999542236328), FLOAT(0.1499999761581421), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40609), FLOAT(0.5), FLOAT(0.5)])
    CallFunction("chr_set_joint_pos", [INT(40601), 'Up_Point', INT(0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(3.0), INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40602), 'Up_Point', INT(0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(3.0), INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40603), 'Up_Point', INT(0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(3.0), INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40604), 'Up_Point', INT(0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(3.0), INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40605), 'Up_Point', INT(0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(3.0), INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40606), 'Up_Point', INT(0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(3.0), INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40607), 'Up_Point', INT(0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(3.0), INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40608), 'Up_Point', INT(0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(3.0), INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(0), FLOAT(3.5), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), INT(0), FLOAT(3.5), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), INT(0), FLOAT(3.5), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), INT(0), FLOAT(3.5), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(508), INT(0), FLOAT(3.5), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(509), INT(0), FLOAT(3.5), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(510), INT(0), FLOAT(3.5), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(511), INT(0), FLOAT(3.5), INT(0)])
    CallFunction("sound_play_se", [INT(41177), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41120), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.428997039794922), FLOAT(1.250999927520752), FLOAT(6.206998825073242), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(29.90099334716797), FLOAT(-119.01998901367188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.5479998588562012), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.420997619628906), FLOAT(1.2729997634887695), FLOAT(6.202999114990234), INT(4), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(19.02099609375), FLOAT(-118.5), FLOAT(-0.0), INT(4), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9689998626708984), INT(4), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(4), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("CHR_ENABLE", [INT(9)])
    CallFunction("CHR_ENABLE", [INT(129)])
    CallFunction("CHR_ENABLE", [INT(153)])
    CallFunction("CHR_ENABLE", [INT(176)])
    CallFunction("CHR_ENABLE", [INT(179)])
    CallFunction("CHR_ENABLE", [INT(140)])
    CallFunction("CHR_ENABLE", [INT(150)])
    CallFunction("CHR_ENABLE", [INT(167)])
    CallFunction("CHR_DISABLE", [INT(105)])
    CallFunction("CHR_DISABLE", [INT(19)])
    CallFunction("CHR_DISABLE", [INT(17)])
    CallFunction("CHR_DISABLE", [INT(18)])
    CallFunction("CHR_DISABLE", [INT(173)])
    CallFunction("CHR_DISABLE", [INT(24)])
    CallFunction("CHR_DISABLE", [INT(23)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40809), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40818), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40821), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40822), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40823), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40824), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40825), INT(0)])
    CallFunction("chr_face", [INT(129), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(140), '#E_2#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(129), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(9), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(129), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(153), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(179), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(176), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(140), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(167), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(150), INT(1), FLOAT(0.5)])
    CallFunction("wait", [INT(2)])
    CallFunction("chr_set_alpha", [INT(1), FLOAT(0.5999999046325684), FLOAT(2.0), INT(0)])
    CallFunction("sound_play_se", [INT(41166), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41178), FLOAT(-2.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41439), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3022), INT(517), INT(1), INT(0), FLOAT(1.2699999809265137), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(517), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(517), FLOAT(0.3999999761581421), FLOAT(2.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(514), INT(0), FLOAT(2.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(515), INT(0), FLOAT(2.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(516), INT(0), FLOAT(2.0), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-16.0), FLOAT(0.6999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.227999687194824), FLOAT(0.9909999370574951), FLOAT(6.621999740600586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(3.625), FLOAT(0.4729999303817749), FLOAT(8.299999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.9159998893737793), FLOAT(0.9289999008178711), FLOAT(6.993000030517578), INT(2), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(3.4670000076293945), FLOAT(0.5889999866485596), FLOAT(8.097000122070312), FLOAT(3.6999998092651367), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("CHR_DISABLE", [INT(9)])
    CallFunction("CHR_DISABLE", [INT(129)])
    CallFunction("CHR_DISABLE", [INT(153)])
    CallFunction("CHR_DISABLE", [INT(176)])
    CallFunction("CHR_DISABLE", [INT(179)])
    CallFunction("CHR_DISABLE", [INT(140)])
    CallFunction("CHR_DISABLE", [INT(150)])
    CallFunction("CHR_DISABLE", [INT(167)])
    CallFunction("CHR_ENABLE", [INT(116)])
    CallFunction("CHR_ENABLE", [INT(0)])
    CallFunction("CHR_ENABLE", [INT(2)])
    CallFunction("CHR_ENABLE", [INT(3)])
    CallFunction("CHR_ENABLE", [INT(6)])
    CallFunction("CHR_ENABLE", [INT(20)])
    CallFunction("CHR_ENABLE", [INT(22)])
    CallFunction("EV_04_14_04_Monitor_Cam", [INT(40810), INT(0), FLOAT(1.6219396591186523)])
    CallFunction("EV_04_14_04_Monitor_Cam", [INT(40811), INT(2), FLOAT(1.3719396591186523)])
    CallFunction("EV_04_14_04_Monitor_Cam", [INT(40812), INT(3), FLOAT(1.5719399452209473)])
    CallFunction("EV_04_14_04_Monitor_Cam", [INT(40813), INT(6), FLOAT(1.471940040588379)])
    CallFunction("chr_unregister_monitor_chr", [INT(40820), INT(149), INT(0)])
    CallFunction("chr_unregister_monitor_chr", [INT(40816), INT(5), INT(0)])
    CallFunction("chr_set_pos", [INT(40816), FLOAT(14.841999053955078), FLOAT(1.747999668121338), FLOAT(5.98699951171875), FLOAT(242.93597412109375)])
    CallFunction("chr_set_pos", [INT(40820), FLOAT(14.953998565673828), FLOAT(2.0239992141723633), FLOAT(5.812999725341797), FLOAT(242.93597412109375)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40816), INT(20), FLOAT(1.5719399452209473)])
    CallFunction("EV_04_14_04_Monitor_Set", [INT(40820), INT(22), FLOAT(1.651939868927002)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(-2), INT(150), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(1), FLOAT(0.5), FLOAT(0.0), '', or1(INT(3), INT(1))])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(505), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(506), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(507), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(508), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(509), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(510), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(511), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(514), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(515), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(516), INT(0), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3023), INT(-2), INT(116), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), FLOAT(0.2999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("chr_move_to", [INT(116), FLOAT(1.6999998092651367), FLOAT(-0.0), FLOAT(6.934000015258789), multiply(FLOAT(2.0), FLOAT(1.1999998092651367)), INT(2), INT(67108864)])
    Command("SetAnimation", [INT(116), INT(2), 'AniEvRun', INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(116), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("chr_set_move_easing", [INT(116), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(40066), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_play_animeclip", [INT(40841), 'open1', INT(0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(11049), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_move", [INT(116)])
    CallFunction("sound_play_se", [INT(11050), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41158), FLOAT(-14.0), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_face", [INT(116), '#E_E#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(116), INT(0), INT(90), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    CallFunction("chr_look_dir", [INT(116), INT(0), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_turn_to", [INT(116), FLOAT(87.0579833984375), FLOAT(230.0), INT(0), INT(3)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_stop_turn", [INT(116)])
    CallFunction("chr_move_to", [INT(116), FLOAT(3.565999984741211), FLOAT(0.0), FLOAT(7.684999465942383), multiply(FLOAT(2.0), FLOAT(1.1999998092651367)), INT(2), or1(INT(67108864), INT(4194304))])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvFootSE_02', FLOAT(2.0), FLOAT(0.34999990463256836)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_look_chr", [INT(116), INT(1), FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(116), '#E_E#M[H]#B_0'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("terminate", [INT(65535), INT(245)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.049999237060547), FLOAT(0.9139997959136963), FLOAT(7.454999923706055), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.792999267578125), FLOAT(104.60598754882812), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.9619998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.245998382568359), FLOAT(1.0029997825622559), FLOAT(7.556999206542969), FLOAT(3.799999237060547), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.7929997444152832), FLOAT(102.68597412109375), FLOAT(3.0), FLOAT(3.799999237060547), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.852999687194824), FLOAT(3.799999237060547), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_chr", [INT(1), '', INT(0), INT(0), INT(0), INT(1), FLOAT(0.0), INT(3)])
    CallFunction("CHR_ENABLE", [INT(9)])
    CallFunction("CHR_ENABLE", [INT(129)])
    CallFunction("CHR_ENABLE", [INT(153)])
    CallFunction("CHR_ENABLE", [INT(176)])
    CallFunction("CHR_ENABLE", [INT(179)])
    CallFunction("CHR_ENABLE", [INT(140)])
    CallFunction("CHR_ENABLE", [INT(150)])
    CallFunction("CHR_ENABLE", [INT(167)])
    CallFunction("CHR_ENABLE", [INT(105)])
    CallFunction("CHR_ENABLE", [INT(0)])
    CallFunction("CHR_ENABLE", [INT(2)])
    CallFunction("CHR_ENABLE", [INT(6)])
    CallFunction("CHR_ENABLE", [INT(4)])
    CallFunction("CHR_ENABLE", [INT(10)])
    CallFunction("CHR_ENABLE", [INT(19)])
    CallFunction("CHR_ENABLE", [INT(12)])
    CallFunction("CHR_ENABLE", [INT(17)])
    CallFunction("CHR_ENABLE", [INT(18)])
    CallFunction("CHR_ENABLE", [INT(173)])
    CallFunction("CHR_ENABLE", [INT(24)])
    CallFunction("CHR_ENABLE", [INT(23)])
    CallFunction("CHR_ENABLE", [INT(20)])
    CallFunction("CHR_ENABLE", [INT(22)])
    CallFunction("CHR_ENABLE", [INT(169)])
    CallFunction("CHR_ENABLE", [INT(63)])
    CallFunction("CHR_ENABLE", [INT(21)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40809), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40810), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40811), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40813), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40814), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40815), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40818), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40821), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40822), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40823), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40824), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40825), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40816), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40820), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40832), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40833), INT(1)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40834), INT(1)])
    CallFunction("sound_play_se", [INT(41121), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(1), FLOAT(0.3999999761581421), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(517), FLOAT(0.5999999046325684), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(1), INT(0), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(517), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), FLOAT(0.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(12.42599868774414), FLOAT(1.299999713897705), FLOAT(6.163000106811523), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.022998809814453), FLOAT(-178.22198486328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.255000114440918), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(13.048999786376953), FLOAT(0.9859998226165771), FLOAT(6.447999954223633), FLOAT(3.59999942779541), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.481998443603516), FLOAT(172.82598876953125), FLOAT(-0.0), FLOAT(3.59999942779541), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.6669998168945312), FLOAT(3.59999942779541), INT(0), INT(-1)])
    CallFunction("CHR_DISABLE", [INT(0)])
    CallFunction("CHR_DISABLE", [INT(2)])
    CallFunction("CHR_DISABLE", [INT(3)])
    CallFunction("CHR_DISABLE", [INT(4)])
    CallFunction("CHR_DISABLE", [INT(5)])
    CallFunction("CHR_DISABLE", [INT(6)])
    CallFunction("CHR_DISABLE", [INT(10)])
    CallFunction("CHR_DISABLE", [INT(11)])
    CallFunction("CHR_DISABLE", [INT(12)])
    CallFunction("CHR_DISABLE", [INT(19)])
    CallFunction("CHR_DISABLE", [INT(105)])
    CallFunction("CHR_DISABLE", [INT(149)])
    CallFunction("CHR_DISABLE", [INT(17)])
    CallFunction("CHR_DISABLE", [INT(18)])
    CallFunction("CHR_DISABLE", [INT(173)])
    CallFunction("CHR_DISABLE", [INT(24)])
    CallFunction("CHR_DISABLE", [INT(23)])
    CallFunction("CHR_DISABLE", [INT(20)])
    CallFunction("CHR_DISABLE", [INT(22)])
    CallFunction("CHR_DISABLE", [INT(169)])
    CallFunction("CHR_DISABLE", [INT(63)])
    CallFunction("CHR_DISABLE", [INT(21)])
    CallFunction("CHR_DISABLE", [INT(140)])
    CallFunction("CHR_DISABLE", [INT(150)])
    CallFunction("CHR_DISABLE", [INT(167)])
    CallFunction("CHR_DISABLE", [INT(116)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40809), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40810), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40811), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40813), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40814), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40815), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40818), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40819), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40821), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40822), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40823), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40824), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40825), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40816), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40820), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40832), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40833), INT(0)])
    CallFunction("EV_04_14_04_Monitor_On", [INT(40834), INT(0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_move_to", [INT(1), FLOAT(20.285995483398438), FLOAT(-0.0), FLOAT(7.929998397827148), FLOAT(2.299999237060547), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(1), INT(1), INT(1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(20.27099609375), FLOAT(1.119999885559082), FLOAT(7.864999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.600997924804688), FLOAT(-16.93199920654297), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.9679994583129883), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(20.501998901367188), FLOAT(1.4479999542236328), FLOAT(7.877998352050781), INT(9), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.840999603271484), FLOAT(-5.371999740600586), FLOAT(-0.0), INT(9), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.757999420166016), INT(9), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(1.5), FLOAT(0.0), INT(3)])
    CallFunction("CHR_DISABLE", [INT(9)])
    CallFunction("CHR_DISABLE", [INT(129)])
    CallFunction("CHR_DISABLE", [INT(153)])
    CallFunction("CHR_DISABLE", [INT(179)])
    CallFunction("CHR_DISABLE", [INT(176)])
    CallFunction("sound_play_se", [INT(40124), FLOAT(-4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_move", [INT(1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41044), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41366), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3024), INT(-2), INT(1), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(0.6999998092651367), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(3.0), INT(1), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(4.5)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28dbc
    set_current_function("EV_04_14_04_END")
    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_04_END

    CallFunction("map_set_color", [FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28e13
    set_current_function("EV_04_14_05")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(1072), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-25.51799774169922), UNDEF(0x0), FLOAT(-116.4739990234375), UNDEF(0x0), FLOAT(-1218.634765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(127.64498901367188), UNDEF(0x0), FLOAT(-135.72796630859375), UNDEF(0x0), FLOAT(-904.10400390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3final__072', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(194), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(103), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(111), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(194), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(103), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(111), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(194), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(103), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(111), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(177), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(103), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(111), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(177), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(194), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#L_7#G[1]#M_0#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#L_7#G[4]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#L_7#G[4]#M[H]#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(177), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(194), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), FLOAT(6.531999588012695), UNDEF(0x0), FLOAT(61.1929931640625), UNDEF(0x0), FLOAT(-217.2509765625), UNDEF(0x0), FLOAT(159.57000732421875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(5.323999404907227), UNDEF(0x0), FLOAT(61.1929931640625), UNDEF(0x0), FLOAT(-218.78900146484375), UNDEF(0x0), FLOAT(163.13299560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(7.946998596191406), UNDEF(0x0), FLOAT(61.222991943359375), UNDEF(0x0), FLOAT(-219.19000244140625), UNDEF(0x0), FLOAT(178.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(8.696998596191406), UNDEF(0x0), FLOAT(61.217987060546875), UNDEF(0x0), FLOAT(-218.51898193359375), UNDEF(0x0), FLOAT(180.10198974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(6.565999984741211), UNDEF(0x0), FLOAT(61.20799255371094), UNDEF(0x0), FLOAT(-219.25), UNDEF(0x0), FLOAT(164.1629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(7.233999252319336), UNDEF(0x0), FLOAT(61.20799255371094), UNDEF(0x0), FLOAT(-218.41497802734375), UNDEF(0x0), FLOAT(172.45697021484375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(103), UNDEF(0x0), FLOAT(13.334999084472656), UNDEF(0x0), FLOAT(61.21299743652344), UNDEF(0x0), FLOAT(-221.6009521484375), UNDEF(0x0), FLOAT(204.01495361328125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(111), UNDEF(0x0), FLOAT(13.653999328613281), UNDEF(0x0), FLOAT(61.18998718261719), UNDEF(0x0), FLOAT(-222.4859619140625), UNDEF(0x0), FLOAT(212.66497802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(9.468997955322266), UNDEF(0x0), FLOAT(61.19999694824219), UNDEF(0x0), FLOAT(-218.24200439453125), UNDEF(0x0), FLOAT(181.1929931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(177), UNDEF(0x0), FLOAT(9.319999694824219), UNDEF(0x0), FLOAT(61.22898864746094), UNDEF(0x0), FLOAT(-224.62896728515625), UNDEF(0x0), FLOAT(221.20599365234375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(194), UNDEF(0x0), FLOAT(10.67300033569336), UNDEF(0x0), FLOAT(61.19999694824219), UNDEF(0x0), FLOAT(-223.47698974609375), UNDEF(0x0), FLOAT(201.6669921875), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-53.21199035644531), UNDEF(0x0), FLOAT(-116.92098999023438), UNDEF(0x0), FLOAT(-1203.57861328125), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(129.7569580078125), UNDEF(0x0), FLOAT(-136.489990234375), UNDEF(0x0), FLOAT(-899.680908203125), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(500.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0), INT(500), UNDEF(0x0), INT(-1450), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(42124), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41288), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(-448.471923828125), UNDEF(0x0), FLOAT(600.0), UNDEF(0x0), FLOAT(-1212.22705078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(502), UNDEF(0x0), FLOAT(87.39199829101562), UNDEF(0x0), FLOAT(-50.0), UNDEF(0x0), FLOAT(-956.951904296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(30), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(-639.706787109375), UNDEF(0x0), FLOAT(600.0), UNDEF(0x0), FLOAT(-1764.015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(246), UNDEF(0x0), 'sound.PlayVoiceCountdownLaegjarn2', UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), FLOAT(2.3999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(-10.647998809814453), UNDEF(0x0), FLOAT(162.24395751953125), UNDEF(0x0), FLOAT(-119.02200317382812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(15), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(42124), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(41288), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.002998352050781), UNDEF(0x0), FLOAT(62.73699951171875), UNDEF(0x0), FLOAT(-219.03594970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.8379993438720703), UNDEF(0x0), FLOAT(-18.108993530273438), UNDEF(0x0), FLOAT(12.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0079998970031738), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.998998641967773), UNDEF(0x0), FLOAT(62.71598815917969), UNDEF(0x0), FLOAT(-219.031005859375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.757999420166016), UNDEF(0x0), FLOAT(-23.90899658203125), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4869999885559082), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(380.64697265625), UNDEF(0x0), FLOAT(400.0), UNDEF(0x0), FLOAT(-1457.15380859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(70), UNDEF(0x0), INT(70), UNDEF(0x0), INT(70), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.3219999074935913), UNDEF(0x0), FLOAT(81.68698120117188), UNDEF(0x0), FLOAT(-202.24200439453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(177), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#L[#50s110]#G[#50s3]#M_0#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40355), UNDEF(0x0), 'Is this...the Heavensturn?!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.708000183105469), UNDEF(0x0), FLOAT(62.26100158691406), UNDEF(0x0), FLOAT(-225.00299072265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.243999481201172), UNDEF(0x0), FLOAT(62.66400146484375), UNDEF(0x0), FLOAT(-218.02294921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.104999542236328), UNDEF(0x0), FLOAT(62.31199645996094), UNDEF(0x0), FLOAT(-224.958984375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.139999389648438), UNDEF(0x0), FLOAT(62.8179931640625), UNDEF(0x0), FLOAT(-218.031982421875), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(7.576000213623047), UNDEF(0x0), FLOAT(62.08399963378906), UNDEF(0x0), FLOAT(-221.95098876953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(177), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(177), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(177), UNDEF(0x0), FLOAT(323.1658935546875), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(177), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40356), UNDEF(0x0), 'Indeed. The inescapable fate of the world', UNDEF(0x0), INT(10), UNDEF(0x0), "once 'Steel' has been subjugated.", UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.285999298095703), UNDEF(0x0), FLOAT(62.71598815917969), UNDEF(0x0), FLOAT(-224.677001953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.541999816894531), UNDEF(0x0), FLOAT(173.428955078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4759998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.299999237060547), UNDEF(0x0), FLOAT(62.7239990234375), UNDEF(0x0), FLOAT(-224.67498779296875), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.181999206542969), UNDEF(0x0), FLOAT(172.18896484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2539997100830078), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.89999771118164), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(177), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s2]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40357), UNDEF(0x0), 'Settle accounts with the Black God and find the tachi', UNDEF(0x0), INT(10), UNDEF(0x0), 'within you.', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(42124), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_05

    CallFunction("EVENT_BEGIN", [INT(1072)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-25.51799774169922), FLOAT(-116.4739990234375), FLOAT(-1218.634765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(127.64498901367188), FLOAT(-135.72796630859375), FLOAT(-904.10400390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("WHITE_FADE_LOAD", [])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3final__072', INT(1)])
    CallFunction("chr_create", [INT(8), '', '', INT(0)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(7), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(177), '', '', INT(0)])
    CallFunction("chr_create", [INT(194), '', '', INT(0)])
    CallFunction("chr_create", [INT(103), '', '', INT(0)])
    CallFunction("chr_create", [INT(111), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(8), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(63), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(7), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(21), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(194), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(103), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(111), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(177), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(8), INT(16)])
    CallFunction("chr_set_flag", [INT(63), INT(16)])
    CallFunction("chr_set_flag", [INT(7), INT(16)])
    CallFunction("chr_set_flag", [INT(20), INT(16)])
    CallFunction("chr_set_flag", [INT(22), INT(16)])
    CallFunction("chr_set_flag", [INT(21), INT(16)])
    CallFunction("chr_set_flag", [INT(169), INT(16)])
    CallFunction("chr_set_flag", [INT(194), INT(16)])
    CallFunction("chr_set_flag", [INT(103), INT(16)])
    CallFunction("chr_set_flag", [INT(111), INT(16)])
    CallFunction("chr_set_flag", [INT(177), INT(16)])
    CallFunction("chr_look_dir", [INT(7), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(8), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(20), INT(40), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(21), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(22), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(63), INT(40), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(103), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(111), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(169), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(177), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(194), INT(50), INT(0), INT(0)])
    CallFunction("chr_face", [INT(7), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#L_7#G[1]#M_0#B_0#S_1'])
    CallFunction("chr_face", [INT(22), '#L_7#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(21), '#L_7#G[4]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(63), '#L_7#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(169), '#L_7#G[4]#M[H]#B_0#S_1'])
    CallFunction("chr_face", [INT(177), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(194), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvHirumiLoop', INT(0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvKintyoLoop', INT(0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvOdorokiLoop', INT(0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvKintyoLoop', INT(0)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvKintyo2Loop', INT(0)])
    CallFunction("portrait_set_pos", [INT(31), INT(0), INT(-1), FLOAT(0.0), INT(0)])
    CallFunction("portrait_show", [INT(31)])
    CallFunction("portrait_set_alpha", [INT(31), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(7), FLOAT(6.531999588012695), FLOAT(61.1929931640625), FLOAT(-217.2509765625), FLOAT(159.57000732421875)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(5.323999404907227), FLOAT(61.1929931640625), FLOAT(-218.78900146484375), FLOAT(163.13299560546875)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(7.946998596191406), FLOAT(61.222991943359375), FLOAT(-219.19000244140625), FLOAT(178.0)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(8.696998596191406), FLOAT(61.217987060546875), FLOAT(-218.51898193359375), FLOAT(180.10198974609375)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(6.565999984741211), FLOAT(61.20799255371094), FLOAT(-219.25), FLOAT(164.1629638671875)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(7.233999252319336), FLOAT(61.20799255371094), FLOAT(-218.41497802734375), FLOAT(172.45697021484375)])
    CallFunction("chr_set_pos", [INT(103), FLOAT(13.334999084472656), FLOAT(61.21299743652344), FLOAT(-221.6009521484375), FLOAT(204.01495361328125)])
    CallFunction("chr_set_pos", [INT(111), FLOAT(13.653999328613281), FLOAT(61.18998718261719), FLOAT(-222.4859619140625), FLOAT(212.66497802734375)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(9.468997955322266), FLOAT(61.19999694824219), FLOAT(-218.24200439453125), FLOAT(181.1929931640625)])
    CallFunction("chr_set_pos", [INT(177), FLOAT(9.319999694824219), FLOAT(61.22898864746094), FLOAT(-224.62896728515625), FLOAT(221.20599365234375)])
    CallFunction("chr_set_pos", [INT(194), FLOAT(10.67300033569336), FLOAT(61.19999694824219), FLOAT(-223.47698974609375), FLOAT(201.6669921875)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-53.21199035644531), FLOAT(-116.92098999023438), FLOAT(-1203.57861328125), INT(5), INT(0), INT(-1)])
    CallFunction("camera_eye", [FLOAT(129.7569580078125), FLOAT(-136.489990234375), FLOAT(-899.680908203125), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(500.0), FLOAT(1.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(500), INT(0), INT(500), INT(-1450), INT(0), INT(0), INT(0), INT(100), INT(100), INT(100), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("sound_play_se", [INT(42124), FLOAT(-2.0), INT(2), FLOAT(0.0), FLOAT(1.0), INT(20), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(40124), FLOAT(-10.0), INT(1), FLOAT(0.0), FLOAT(0.7999999523162842), INT(20), INT(0), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("sound_play_se", [INT(41288), FLOAT(-6.0), INT(1), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(501), FLOAT(-448.471923828125), FLOAT(600.0), FLOAT(-1212.22705078125), INT(0), INT(0), INT(0), INT(100), INT(100), INT(100), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(502), FLOAT(87.39199829101562), FLOAT(-50.0), FLOAT(-956.951904296875), INT(0), INT(0), INT(0), INT(30), INT(30), INT(30), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(503), FLOAT(-639.706787109375), FLOAT(600.0), FLOAT(-1764.015625), INT(0), INT(0), INT(0), INT(100), INT(100), INT(100), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("portrait_set_alpha", [INT(31), FLOAT(0.19999998807907104), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65535), INT(246), 'sound.PlayVoiceCountdownLaegjarn2', FLOAT(-7.0), FLOAT(2.3999996185302734)])
    CallFunction("wait", [INT(1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(504), FLOAT(-10.647998809814453), FLOAT(162.24395751953125), FLOAT(-119.02200317382812), INT(0), INT(0), INT(0), INT(15), INT(15), INT(15), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(42124), FLOAT(-8.0), INT(1)])
    CallFunction("sound_stop_se", [INT(41288), INT(3)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.002998352050781), FLOAT(62.73699951171875), FLOAT(-219.03594970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.8379993438720703), FLOAT(-18.108993530273438), FLOAT(12.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0079998970031738), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.998998641967773), FLOAT(62.71598815917969), FLOAT(-219.031005859375), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.757999420166016), FLOAT(-23.90899658203125), FLOAT(8.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4869999885559082), INT(10), INT(0), INT(-1)])
    CallFunction("portrait_set_alpha", [INT(31), FLOAT(0.3999999761581421), FLOAT(6.0), INT(0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(505), FLOAT(380.64697265625), FLOAT(400.0), FLOAT(-1457.15380859375), INT(0), INT(0), INT(0), INT(70), INT(70), INT(70), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(-2), FLOAT(0.3219999074935913), FLOAT(81.68698120117188), FLOAT(-202.24200439453125), INT(0), INT(0), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(20), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(20), INT(177), FLOAT(0.5)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(20), INT(15), INT(14), '<#L[#50s110]#G[#50s3]#M_0#B_0#S_1>', INT(11), INT(40355), 'Isso é... a Virada Celestial?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.708000183105469), FLOAT(62.26100158691406), FLOAT(-225.00299072265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(8.243999481201172), FLOAT(62.66400146484375), FLOAT(-218.02294921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(9.104999542236328), FLOAT(62.31199645996094), FLOAT(-224.958984375), INT(10), INT(0), INT(-1)])
    CallFunction("camera_eye", [FLOAT(8.139999389648438), FLOAT(62.8179931640625), FLOAT(-218.031982421875), INT(10), INT(0), INT(-1)])
    CallFunction("portrait_set_alpha", [INT(31), FLOAT(0.5999999046325684), FLOAT(4.0), INT(0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(-2), FLOAT(7.576000213623047), FLOAT(62.08399963378906), FLOAT(-221.95098876953125), INT(0), INT(0), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("chr_look_reset", [INT(177), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(177), INT(20), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(177), FLOAT(323.1658935546875), FLOAT(120.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(177), INT(15), INT(14), '<#E[3]#M_2#B_0>', INT(11), INT(40356), 'Exato. O destino inevitável do mundo', INT(10), 'uma vez que o "Aço" for subjugado.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(9.285999298095703), FLOAT(62.71598815917969), FLOAT(-224.677001953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.541999816894531), FLOAT(173.428955078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4759998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(9.299999237060547), FLOAT(62.7239990234375), FLOAT(-224.67498779296875), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.181999206542969), FLOAT(172.18896484375), FLOAT(-0.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2539997100830078), INT(10), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.89999771118164), INT(10), INT(0), INT(-1)])
    CallFunction("portrait_set_alpha", [INT(31), FLOAT(0.7999999523162842), FLOAT(5.0), INT(0)])
    Command("Cmd_text_06", [INT(177), INT(15), INT(14), '<#E[#50s2]#M_2#B_0>', INT(11), INT(40357), 'Ajuste as contas com o Deus Negro e encontre a tachi', INT(10), 'dentro de você.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_se", [INT(42124), INT(1)])
    CallFunction("sound_stop_se", [INT(40124), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a850
    set_current_function("EV_04_14_05_END")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_05_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a874
    set_current_function("EV_04_14_06")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(1073), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.245999336242676), UNDEF(0x0), FLOAT(35.62098693847656), UNDEF(0x0), FLOAT(-1.9930000305175781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1599998474121094), UNDEF(0x0), FLOAT(-1.8389997482299805), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.438999176025391), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3final__072', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/ev3etc_04', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr5124_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0131_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr0132_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr5124_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L_7#G[1]#M[F]#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_7#G[3]#M[2+3]#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_7#G[4]#M[H]#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#L_7#G[4]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), '#E_2#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), '#L_7#G[3]#M[F]#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), '#L_7#G[1]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo3Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDissapearMantFrontLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(-27.12299346923828), UNDEF(0x0), FLOAT(96.15798950195312), UNDEF(0x0), FLOAT(108.72598266601562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(30), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(44.77699279785156), UNDEF(0x0), FLOAT(96.00497436523438), UNDEF(0x0), FLOAT(48.34999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(15), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(502), UNDEF(0x0), FLOAT(-54.19099426269531), UNDEF(0x0), FLOAT(94.71298217773438), UNDEF(0x0), FLOAT(24.94499969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(-36.17498779296875), UNDEF(0x0), FLOAT(95.64999389648438), UNDEF(0x0), FLOAT(-52.92498779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(15), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'M_monitor', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.009109999984502792), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-10.210399627685547), UNDEF(0x0), FLOAT(150.78466796875), UNDEF(0x0), FLOAT(0.7103898525238037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.88931941986084), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.619937896728516), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(-0.23100000619888306), UNDEF(0x0), FLOAT(34.56999206542969), UNDEF(0x0), FLOAT(-4.19999885559082), UNDEF(0x0), FLOAT(83.66897583007812), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-4.0279998779296875), UNDEF(0x0), FLOAT(34.59199523925781), UNDEF(0x0), FLOAT(-7.231998443603516), UNDEF(0x0), FLOAT(118.39297485351562), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-3.187999725341797), UNDEF(0x0), FLOAT(34.584991455078125), UNDEF(0x0), FLOAT(-6.796998977661133), UNDEF(0x0), FLOAT(174.72296142578125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-1.9379997253417969), UNDEF(0x0), FLOAT(34.57899475097656), UNDEF(0x0), FLOAT(-5.98499870300293), UNDEF(0x0), FLOAT(106.59698486328125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-1.2129998207092285), UNDEF(0x0), FLOAT(34.58099365234375), UNDEF(0x0), FLOAT(-6.715000152587891), UNDEF(0x0), FLOAT(112.03997802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(0.38499999046325684), UNDEF(0x0), FLOAT(34.57899475097656), UNDEF(0x0), FLOAT(-6.184000015258789), UNDEF(0x0), FLOAT(86.53997802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0), FLOAT(-4.319999694824219), UNDEF(0x0), FLOAT(34.670989990234375), UNDEF(0x0), FLOAT(-9.227996826171875), UNDEF(0x0), FLOAT(93.36398315429688), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), FLOAT(-3.7360000610351562), UNDEF(0x0), FLOAT(34.60198974609375), UNDEF(0x0), FLOAT(-8.75), UNDEF(0x0), FLOAT(94.197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-3.6579999923706055), UNDEF(0x0), FLOAT(34.582000732421875), UNDEF(0x0), FLOAT(-5.375999450683594), UNDEF(0x0), FLOAT(100.79397583007812), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(-2.788999557495117), UNDEF(0x0), FLOAT(34.64698791503906), UNDEF(0x0), FLOAT(-12.263999938964844), UNDEF(0x0), FLOAT(89.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-0.8849999904632568), UNDEF(0x0), FLOAT(34.589996337890625), UNDEF(0x0), FLOAT(-8.340999603271484), UNDEF(0x0), FLOAT(92.260986328125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-0.3309999704360962), UNDEF(0x0), FLOAT(34.593994140625), UNDEF(0x0), FLOAT(-9.178997039794922), UNDEF(0x0), FLOAT(100.51498413085938), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-4.822999954223633), UNDEF(0x0), FLOAT(34.59199523925781), UNDEF(0x0), FLOAT(-6.69999885559082), UNDEF(0x0), FLOAT(113.92498779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-2.2170000076293945), UNDEF(0x0), FLOAT(34.55499267578125), UNDEF(0x0), FLOAT(-0.8179998397827148), UNDEF(0x0), FLOAT(102.11099243164062), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-2.564999580383301), UNDEF(0x0), FLOAT(34.550994873046875), UNDEF(0x0), FLOAT(0.17299997806549072), UNDEF(0x0), FLOAT(107.66998291015625), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-2.9979991912841797), UNDEF(0x0), FLOAT(34.56199645996094), UNDEF(0x0), FLOAT(-1.5109996795654297), UNDEF(0x0), FLOAT(93.875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-2.2170000076293945), UNDEF(0x0), FLOAT(34.55499267578125), UNDEF(0x0), FLOAT(-0.8179998397827148), UNDEF(0x0), FLOAT(102.11099243164062), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(-2.913999557495117), UNDEF(0x0), FLOAT(39.68299865722656), UNDEF(0x0), FLOAT(-15.770000457763672), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.86299991607666), UNDEF(0x0), FLOAT(35.71299743652344), UNDEF(0x0), FLOAT(-1.669999599456787), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.359999656677246), UNDEF(0x0), FLOAT(0.7209999561309814), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.675998687744141), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L[7]#M[#65s76+17+5666+8676+17+5666676+17+56666#0x]#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(42124), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40801), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40801), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(0.34999990463256836), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(246), UNDEF(0x0), 'sound.PlayVoiceCountdownLaegjarn3', UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), FLOAT(3.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'Masked Caster', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40358), UNDEF(0x0), '<C2>Dear, oh, dear... Would that this could have ended as', UNDEF(0x0), INT(10), UNDEF(0x0), 'merely a dream.', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3429994583129883), UNDEF(0x0), FLOAT(36.12799072265625), UNDEF(0x0), FLOAT(-0.3739999532699585), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.267999649047852), UNDEF(0x0), FLOAT(-35.93998718261719), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2960000038146973), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.239999771118164), UNDEF(0x0), FLOAT(36.06498718261719), UNDEF(0x0), FLOAT(-0.6970000267028809), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.187999725341797), UNDEF(0x0), FLOAT(-39.17999267578125), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1979999542236328), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'Masked Swordsman', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40359), UNDEF(0x0), '<C2>Alas, there is nothing for it. Only our regrets', UNDEF(0x0), INT(10), UNDEF(0x0), 'to redress.', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0455_c01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv86035', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0455_c01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv86035', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(41018), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.1569995880126953), UNDEF(0x0), FLOAT(36.00999450683594), UNDEF(0x0), FLOAT(-0.809999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.931999683380127), UNDEF(0x0), FLOAT(11.859996795654297), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.41600000858306885), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4490000009536743), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(10501), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(40801), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'Blonde Woman', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40360), UNDEF(0x0), 'Forgive us for placing this burden upon you all anew.', UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.934000015258789), UNDEF(0x0), FLOAT(35.66899108886719), UNDEF(0x0), FLOAT(-4.868999481201172), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.2519989013671875), UNDEF(0x0), FLOAT(-155.7099609375), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.399993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.8859996795654297), UNDEF(0x0), FLOAT(35.740997314453125), UNDEF(0x0), FLOAT(-5.108999252319336), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6519994735717773), UNDEF(0x0), FLOAT(-156.78997802734375), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.385000228881836), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_E#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(40304), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.758999824523926), UNDEF(0x0), FLOAT(35.94200134277344), UNDEF(0x0), FLOAT(-5.209999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6519999504089355), UNDEF(0x0), FLOAT(-155.78997802734375), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8839998245239258), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9939999580383301), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.00019999995129182935), UNDEF(0x0), FLOAT(6.999998004175723e-05), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.18000000715255737), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#L[#60s7]#G[#60s7]#M[#60s2+6]#B_0#S[#60s1]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40361), UNDEF(0x0), '(*gasp*)', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(42124), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_06

    CallFunction("EVENT_BEGIN", [INT(1073)])
    CallFunction("camera_lookat", [FLOAT(-3.245999336242676), FLOAT(35.62098693847656), FLOAT(-1.9930000305175781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.1599998474121094), FLOAT(-1.8389997482299805), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.438999176025391), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("WHITE_FADE_LOAD", [])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3final__072', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/ev3etc_04', INT(1)])
    CallFunction("chr_create", [INT(121), '', '', INT(0)])
    CallFunction("chr_create", [INT(140), '', '', INT(0)])
    CallFunction("chr_create", [INT(14), '', '', INT(0)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(62), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(108), '', '', INT(0)])
    CallFunction("chr_create", [INT(112), '', '', INT(0)])
    CallFunction("chr_create", [INT(151), '', '', INT(0)])
    CallFunction("chr_create", [INT(152), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr5124_c10', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr0131_c10', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr0132_c10', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr5124_c11', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'ef_obj_a305', '', or1(INT(4), INT(8))])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(14), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(108), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(112), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(121), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(140), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(151), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(152), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40303), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40304), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("CHR_ERASE", [INT(1)])
    CallFunction("chr_set_alpha", [INT(1), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("CHR_ERASE", [INT(40304)])
    CallFunction("chr_face", [INT(23), '#L_7#G[1]#M[F]#B_0#S_1'])
    CallFunction("chr_face", [INT(17), '#L_7#G[3]#M[2+3]#B_0#S_1'])
    CallFunction("chr_face", [INT(18), '#L_7#G[4]#M[H]#B_0#S_1'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#L_7#G[4]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(62), '#L_7#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(14), '#E_2#M[2]#B_0'])
    CallFunction("chr_face", [INT(151), '#L_7#G[3]#M[F]#B_0#S_1'])
    CallFunction("chr_face", [INT(152), '#L_7#G[1]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(108), '#L_7#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(112), '#L_7#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(140), '#E_2#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(23), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(17), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(24), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(173), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(62), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(14), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(121), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(151), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(152), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(108), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(112), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(140), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(40301), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(40302), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(40303), INT(50), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(40304), INT(50), INT(0), INT(0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvKintyoLoop', INT(0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvKintyo2Loop', INT(0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvOdorokiLoop', INT(0)])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvHirumiLoop', INT(0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvKintyo3Loop', INT(0)])
    CallFunction("chr_face", [INT(40304), '#E[3]#M_2#B_0'])
    Command("SetAnimation", [INT(40302), INT(3), 'AniDissapearMantFrontLoop'])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvUdegumiLoop'])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(500), FLOAT(-27.12299346923828), FLOAT(96.15798950195312), FLOAT(108.72598266601562), INT(0), INT(0), INT(0), INT(30), INT(30), INT(30), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(501), FLOAT(44.77699279785156), FLOAT(96.00497436523438), FLOAT(48.34999084472656), INT(0), INT(0), INT(0), INT(15), INT(15), INT(15), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(502), FLOAT(-54.19099426269531), FLOAT(94.71298217773438), FLOAT(24.94499969482422), INT(0), INT(0), INT(0), INT(10), INT(10), INT(10), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(503), FLOAT(-36.17498779296875), FLOAT(95.64999389648438), FLOAT(-52.92498779296875), INT(0), INT(0), INT(0), INT(15), INT(15), INT(15), FLOAT(0.0)])
    CallFunction("effect_play", [INT(65535), INT(3002), INT(-2), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40801), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'world', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("chr_set_monitor", [INT(40801), 'M_monitor', INT(0), INT(2), INT(0)])
    CallFunction("chr_register_monitor_chr", [INT(40801), INT(1), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("chr_get_monitor_offscreen_id", [INT(40801), INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("camera_lookat_chr2", [INT(1), '', FLOAT(-0.009109999984502792), FLOAT(1.3999996185302734), FLOAT(-0.0), FLOAT(0.0), INT(3), LoadVar("VAR_0")])
    CallFunction("camera_rotate_chr", [INT(1), FLOAT(-10.210399627685547), FLOAT(150.78466796875), FLOAT(0.7103898525238037), FLOAT(0.0), INT(3), LoadVar("VAR_0")])
    CallFunction("camera_distance", [FLOAT(3.88931941986084), FLOAT(0.0), INT(3), LoadVar("VAR_0")])
    CallFunction("camera_fov", [FLOAT(15.619937896728516), FLOAT(0.0), INT(3), LoadVar("VAR_0")])
    CallFunction("portrait_set_pos", [INT(31), INT(0), INT(-1), FLOAT(0.0), INT(0)])
    CallFunction("portrait_show", [INT(31)])
    CallFunction("portrait_set_alpha", [INT(31), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [INT(14), FLOAT(-0.23100000619888306), FLOAT(34.56999206542969), FLOAT(-4.19999885559082), FLOAT(83.66897583007812)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-4.0279998779296875), FLOAT(34.59199523925781), FLOAT(-7.231998443603516), FLOAT(118.39297485351562)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-3.187999725341797), FLOAT(34.584991455078125), FLOAT(-6.796998977661133), FLOAT(174.72296142578125)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-1.9379997253417969), FLOAT(34.57899475097656), FLOAT(-5.98499870300293), FLOAT(106.59698486328125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-1.2129998207092285), FLOAT(34.58099365234375), FLOAT(-6.715000152587891), FLOAT(112.03997802734375)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(0.38499999046325684), FLOAT(34.57899475097656), FLOAT(-6.184000015258789), FLOAT(86.53997802734375)])
    CallFunction("chr_set_pos", [INT(108), FLOAT(-4.319999694824219), FLOAT(34.670989990234375), FLOAT(-9.227996826171875), FLOAT(93.36398315429688)])
    CallFunction("chr_set_pos", [INT(112), FLOAT(-3.7360000610351562), FLOAT(34.60198974609375), FLOAT(-8.75), FLOAT(94.197998046875)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-3.6579999923706055), FLOAT(34.582000732421875), FLOAT(-5.375999450683594), FLOAT(100.79397583007812)])
    CallFunction("chr_set_pos", [INT(140), FLOAT(-2.788999557495117), FLOAT(34.64698791503906), FLOAT(-12.263999938964844), FLOAT(89.0009765625)])
    CallFunction("chr_set_pos", [INT(151), FLOAT(-0.8849999904632568), FLOAT(34.589996337890625), FLOAT(-8.340999603271484), FLOAT(92.260986328125)])
    CallFunction("chr_set_pos", [INT(152), FLOAT(-0.3309999704360962), FLOAT(34.593994140625), FLOAT(-9.178997039794922), FLOAT(100.51498413085938)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-4.822999954223633), FLOAT(34.59199523925781), FLOAT(-6.69999885559082), FLOAT(113.92498779296875)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-2.2170000076293945), FLOAT(34.55499267578125), FLOAT(-0.8179998397827148), FLOAT(102.11099243164062)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-2.564999580383301), FLOAT(34.550994873046875), FLOAT(0.17299997806549072), FLOAT(107.66998291015625)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-2.9979991912841797), FLOAT(34.56199645996094), FLOAT(-1.5109996795654297), FLOAT(93.875)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-2.2170000076293945), FLOAT(34.55499267578125), FLOAT(-0.8179998397827148), FLOAT(102.11099243164062)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(-2.913999557495117), FLOAT(39.68299865722656), FLOAT(-15.770000457763672), FLOAT(0.0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(40801), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-2.86299991607666), FLOAT(35.71299743652344), FLOAT(-1.669999599456787), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.359999656677246), FLOAT(0.7209999561309814), FLOAT(-3.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.675998687744141), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(4.0), FLOAT(2.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(18), '#L[7]#M[#65s76+17+5666+8676+17+5666676+17+56666#0x]#B_0#S_1'])
    CallFunction("sound_play_se", [INT(42124), FLOAT(-8.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(20), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(40124), FLOAT(-14.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(20), INT(0), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(18), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_look_dir", [INT(17), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_dir", [INT(173), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_chr", [INT(17), INT(40801), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_chr", [INT(173), INT(40801), FLOAT(0.6999998092651367)])
    CallFunction("portrait_set_alpha", [INT(31), FLOAT(0.34999990463256836), FLOAT(6.0), INT(0)])
    Command("Cmd_system_03", [INT(65535), INT(246), 'sound.PlayVoiceCountdownLaegjarn3', FLOAT(-7.0), FLOAT(3.1999998092651367)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(40303), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("mes_set_auto", [INT(1)])
    CallFunction("chr_set_display_name", [INT(40303), 'Conjurador Mascarado'])
    Command("Cmd_text_06", [INT(40303), INT(15), INT(14), '<#E_0#M_0#B_0>', INT(11), INT(40358), '<C2>Céus... Quem dera que isso pudesse ter acabado', INT(10), 'como um mero sonho.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-2.3429994583129883), FLOAT(36.12799072265625), FLOAT(-0.3739999532699585), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.267999649047852), FLOAT(-35.93998718261719), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2960000038146973), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.239999771118164), FLOAT(36.06498718261719), FLOAT(-0.6970000267028809), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.187999725341797), FLOAT(-39.17999267578125), FLOAT(-7.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1979999542236328), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("portrait_set_alpha", [INT(31), FLOAT(0.5), FLOAT(6.0), INT(0)])
    CallFunction("chr_look_reset", [INT(40302), FLOAT(1.299999713897705)])
    CallFunction("chr_look_dir", [INT(40302), INT(-15), INT(0), FLOAT(1.299999713897705)])
    CallFunction("chr_set_display_name", [INT(40302), 'Espadachim Mascarado'])
    Command("Cmd_text_06", [INT(40302), INT(15), INT(14), '<#E_0#M_0#B_0>', INT(11), INT(40359), '<C2>Infelizmente, não há o que fazer. Apenas nossos', INT(10), 'arrependimentos para consertar.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(40301), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40304), FLOAT(0.5)])
    Command("SetAnimation", [INT(40301), INT(3), 'AniAttachEqu0455_c01'])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEv86035', INT(-1), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(40304), INT(3), 'AniAttachEqu0455_c01'])
    Command("SetAnimation", [INT(40304), INT(2), 'AniEv86035', INT(-1), FLOAT(0.5999999046325684)])
    CallFunction("sound_play_se", [INT(41018), FLOAT(-10.0), FLOAT(1.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40301), INT(29), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-2.1569995880126953), FLOAT(36.00999450683594), FLOAT(-0.809999942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.931999683380127), FLOAT(11.859996795654297), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.41600000858306885), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.4490000009536743), INT(4), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(4), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(10501), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("portrait_set_alpha", [INT(31), FLOAT(0.6999998092651367), FLOAT(6.0), INT(0)])
    CallFunction("CHR_ERASE", [INT(40301)])
    CallFunction("CHR_SHOW", [INT(40304)])
    CallFunction("chr_set_flag", [INT(40304), INT(16)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_look_chr", [INT(40304), INT(40801), FLOAT(0.7999999523162842)])
    CallFunction("chr_set_look_ik_influence", [INT(40304), FLOAT(0.6999998092651367), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    CallFunction("chr_set_display_name", [INT(40304), 'Mulher Loira'])
    Command("Cmd_text_06", [INT(40304), INT(15), INT(14), '<#E_8#M_2#B_0>', INT(11), INT(40360), 'Perdoem-nos por colocar este fardo sobre vocês novamente.'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("camera_lookat", [FLOAT(-3.934000015258789), FLOAT(35.66899108886719), FLOAT(-4.868999481201172), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.2519989013671875), FLOAT(-155.7099609375), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.399993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.8859996795654297), FLOAT(35.740997314453125), FLOAT(-5.108999252319336), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.6519994735717773), FLOAT(-156.78997802734375), FLOAT(2.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.385000228881836), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_face", [INT(121), '#E_E#M[H]#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(121), INT(0), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_chr", [INT(121), INT(40304), FLOAT(0.7999999523162842)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-3.758999824523926), FLOAT(35.94200134277344), FLOAT(-5.209999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.6519999504089355), FLOAT(-155.78997802734375), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8839998245239258), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9939999580383301), INT(10), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.0), FLOAT(0.2999999523162842)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("portrait_set_alpha", [INT(31), FLOAT(0.7999999523162842), FLOAT(6.0), INT(0)])
    CallFunction("chr_start_eye_dart", [INT(121), FLOAT(0.00019999995129182935), FLOAT(6.999998004175723e-05), FLOAT(0.1499999761581421), FLOAT(0.18000000715255737)])
    Command("Cmd_text_06", [INT(121), INT(15), INT(14), '<#L[#60s7]#G[#60s7]#M[#60s2+6]#B_0#S[#60s1]>', INT(11), INT(40361), '(*suspiro*)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_se", [INT(42124), INT(1)])
    CallFunction("sound_stop_se", [INT(40124), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(3)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x2c982
    set_current_function("EV_04_14_06_END")
    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_06_END

    CallFunction("event_reset_allskip", [])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c9b5
    set_current_function("EV_04_14_07")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(1074), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.599998474121094), UNDEF(0x0), FLOAT(2.1999998092651367), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.191999435424805), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_07

    CallFunction("EVENT_BEGIN", [INT(1074)])
    CallFunction("camera_lookat", [FLOAT(0.0), FLOAT(1.0), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.599998474121094), FLOAT(2.1999998092651367), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.191999435424805), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cb5c
    set_current_function("EV_04_14_07_END")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_07_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()