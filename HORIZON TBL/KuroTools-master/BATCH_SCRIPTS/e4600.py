from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "e4600",
	varin= [],
	varout= [],
    )
    add_function(
	name= "CHR_CUTIN_RD",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.3999996185302734), FLOAT(0.0), INT(190), INT(2)],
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
	name= "CHR_SHOW",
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
	name= "DOF_OFF",
	input_args  = [],
	output_args = [],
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
	name= "EV_04_06_02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_06_02_AVATAR_MOVE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_06_02_BARRIER_BREAK",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_06_02_BARRIER_CREATE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_06_02_END",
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
	name= "camera_follow_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_follow_chr_offset",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_follow_chr_reset",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "chr_set_animeclip_blend_easing",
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
	name= "chr_set_joint_scl",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "screen_blur_end",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_blur_set_camera",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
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
	name= "screen_dof_set_enable",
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
	name= "sound_stop_se",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "ui_set_cutin_camera",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(-1.0)],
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
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x7dec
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
#original file addr: 0x7e02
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
#original file addr: 0x7e2c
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
#original file addr: 0x7e47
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
#original file addr: 0x7e62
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
#original file addr: 0x7e96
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
#original file addr: 0x7eac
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
#original file addr: 0x7ec7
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
#original file addr: 0x7ee7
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
#original file addr: 0x7f0c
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
#original file addr: 0x7f36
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
#original file addr: 0x7f56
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
#original file addr: 0x7f85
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
#original file addr: 0x7fb4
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
#original file addr: 0x7fe3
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
#original file addr: 0x8008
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
#original file addr: 0x802d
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
#original file addr: 0x8048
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
#original file addr: 0x805e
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
#original file addr: 0x8083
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
#original file addr: 0x80a8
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
#original file addr: 0x80be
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
#original file addr: 0x80cb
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
#original file addr: 0x8104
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
#original file addr: 0x811f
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
#original file addr: 0x8135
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
#original file addr: 0x8142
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
#original file addr: 0x815d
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
#original file addr: 0x8182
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
#original file addr: 0x81a2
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
#original file addr: 0x81cc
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
#original file addr: 0x81f1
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
#original file addr: 0x820c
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
#original file addr: 0x8227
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
#original file addr: 0x8260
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
#original file addr: 0x827b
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
#original file addr: 0x82b4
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
#original file addr: 0x82e8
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
#original file addr: 0x8326
    set_current_function("camera_follow_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(32), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_follow_chr

    Command("Cmd_camera_20", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8355
    set_current_function("camera_follow_chr_reset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(33), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_follow_chr_reset

    Command("Cmd_camera_21", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x836b
    set_current_function("camera_follow_chr_offset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_follow_chr_offset

    Command("Cmd_camera_22", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x839a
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
#original file addr: 0x83b0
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
#original file addr: 0x83c6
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
#original file addr: 0x83e5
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
#original file addr: 0x83fd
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
#original file addr: 0x8421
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
#original file addr: 0x842e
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
#original file addr: 0x844e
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
#original file addr: 0x845b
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
#original file addr: 0x8471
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
#original file addr: 0x8487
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
#original file addr: 0x84ac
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
#original file addr: 0x84db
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
#original file addr: 0x8500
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
#original file addr: 0x8548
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
#original file addr: 0x859f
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
#original file addr: 0x85c9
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
#original file addr: 0x85f3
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
#original file addr: 0x8633
    set_current_function("screen_blur_set_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_blur_set_camera

    Command("Cmd_unknown_8_01", [LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_9", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8671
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
#original file addr: 0x86cd
    set_current_function("screen_blur_end")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_blur_end

    Command("Cmd_unknown_8_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x86e8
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
#original file addr: 0x86fe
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
#original file addr: 0x871e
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
#original file addr: 0x874d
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
#original file addr: 0x8768
    set_current_function("ui_set_cutin_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_set_cutin_camera

    Command("Cmd_ui_10", [LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_10", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x87ab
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
#original file addr: 0x87c6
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
#original file addr: 0x87e1
    set_current_function("CROSS_FADE")
    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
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
#original file addr: 0x8821
    set_current_function("DOF_OFF")
    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

#Instructions DOF_OFF

    CallFunction("screen_dof_set_enable", [INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x883f
    set_current_function("CHR_SHOW")
    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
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
#original file addr: 0x887e
    set_current_function("CHR_ERASE")
    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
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
#original file addr: 0x88bd
    set_current_function("EFFECT_PLAY_ATTACH")
    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 52,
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
#original file addr: 0x8954
    set_current_function("EFFECT_PLAY_POS")
    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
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
#original file addr: 0x89d4
    set_current_function("CHR_CUTIN_RD")
    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1920), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), INT(1920), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

#Instructions CHR_CUTIN_RD

    CallFunction("chr_set_dynamic_bone_influence", [LoadVar("PARAM_4"), FLOAT(0.0), FLOAT(0.0), '', INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_4"), INT(2)])
    CallFunction("ui_create_cutin", [LoadVar("PARAM_5"), INT(2), INT(-1)])
    CallFunction("ui_cutin_add_chr", [LoadVar("PARAM_5"), LoadVar("PARAM_4")])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(0), subtract(INT(1920), INT(550)), subtract(INT(1080), INT(550)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(1), INT(1920), subtract(INT(1080), INT(550)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(2), subtract(INT(1920), INT(650)), subtract(INT(1080), INT(75)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(3), INT(1920), subtract(INT(1080), INT(75)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_camera", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_2"), LoadVar("PARAM_3"), INT(0), INT(0), LoadVar("PARAM_1"), INT(0), LoadVar("PARAM_0"), FLOAT(-1.0)])
    CallFunction("ui_open_cutin", [LoadVar("PARAM_5"), FLOAT(0.2999999523162842)])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8baf
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8bb8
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
#original file addr: 0x8bd0
    set_current_function("EV_04_06_02_AVATAR_MOVE")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(43060), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(43060), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(-7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(21.0), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(43060), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(-7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(21), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(10.5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(21.0), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(43060), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(10.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(21), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(10.5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(35.0), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(43060), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(10.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(31.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(35.0), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(43060), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(101.5), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions EV_04_06_02_AVATAR_MOVE

    CallFunction("chr_move_to", [INT(40601), FLOAT(0.0), FLOAT(0.2999999523162842), FLOAT(-7.0), FLOAT(7.0), INT(2), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_easing", [INT(40601), INT(0), INT(0)])
    CallFunction("chr_wait_move", [INT(40601)])
    CallFunction("chr_move_to", [INT(40601), FLOAT(0.0), FLOAT(0.2999999523162842), FLOAT(7.0), FLOAT(7.0), INT(2), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_easing", [INT(40601), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(43060), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_stop", [INT(65535), INT(501), INT(0), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3003), INT(-2), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_wait_move", [INT(40601)])
    CallFunction("chr_move_to", [INT(40601), FLOAT(-7.0), FLOAT(0.2999999523162842), FLOAT(7.0), FLOAT(7.0), INT(2), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_easing", [INT(40601), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(43060), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_stop", [INT(65535), INT(502), INT(0), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3003), INT(-2), INT(-7), INT(0), INT(7), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_wait_move", [INT(40601)])
    CallFunction("chr_move_to", [INT(40601), FLOAT(-7.0), FLOAT(0.2999999523162842), FLOAT(21.0), FLOAT(7.0), INT(2), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_easing", [INT(40601), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(43060), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_stop", [INT(65535), INT(503), INT(0), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3003), INT(-2), INT(-7), INT(0), INT(21), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_wait_move", [INT(40601)])
    CallFunction("chr_move_to", [INT(40601), FLOAT(10.5), FLOAT(0.2999999523162842), FLOAT(21.0), FLOAT(7.0), INT(2), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_easing", [INT(40601), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("sound_play_se", [INT(43060), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3003), INT(-2), FLOAT(10.5), INT(0), INT(21), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_wait_move", [INT(40601)])
    CallFunction("chr_move_to", [INT(40601), FLOAT(10.5), FLOAT(0.2999999523162842), FLOAT(35.0), FLOAT(7.0), INT(2), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_easing", [INT(40601), INT(0), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(43060), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_stop", [INT(65535), INT(505), INT(0), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3003), INT(-2), FLOAT(10.5), INT(0), FLOAT(31.5), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_wait_move", [INT(40601)])
    CallFunction("chr_move_to", [INT(40601), FLOAT(0.0), FLOAT(0.2999999523162842), FLOAT(35.0), FLOAT(7.0), INT(2), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_easing", [INT(40601), INT(0), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(43060), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_stop", [INT(65535), INT(506), INT(0), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3003), INT(-2), INT(0), INT(0), INT(35), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_wait_move", [INT(40601)])
    CallFunction("chr_move_to", [INT(40601), FLOAT(0.0), FLOAT(0.2999999523162842), FLOAT(101.5), FLOAT(7.0), INT(2), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_easing", [INT(40601), INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9592
    set_current_function("EV_04_06_02_BARRIER_CREATE")
    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41273), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1064), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1064), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1064), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1064), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1064), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41627), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(507), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(509), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(512), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(512), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(512), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(513), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(513), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(513), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(514), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(514), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(514), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(515), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(516), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(516), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1064), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(517), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(517), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(518), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(518), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(518), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1064), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(519), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(17.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(519), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(519), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

#Instructions EV_04_06_02_BARRIER_CREATE

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", FLOAT(100.625))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", FLOAT(1.75))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("sound_play_se", [INT(41273), FLOAT(-2.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(1064), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(501), INT(0), INT(0), LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(1064), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(502), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(1))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_play_se", [INT(1064), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(503), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(2))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(1064), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(504), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(3))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(1064), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(505), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(4))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(506), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(5))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    CallFunction("sound_play_se", [INT(41627), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(507), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(6))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(508), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(7))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(508), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(508), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(509), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(8))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(509), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(509), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(510), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(9))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(510), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(510), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(511), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(10))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(511), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(511), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(512), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(11))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(512), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(512), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(513), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(12))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(513), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(513), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(514), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(13))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(514), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(514), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(515), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(14))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(515), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(515), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(516), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(15))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(516), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(516), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    CallFunction("sound_play_se", [INT(1064), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(517), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(16))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(517), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(517), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(518), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(17))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(518), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(518), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    CallFunction("sound_play_se", [INT(1064), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3013), INT(519), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(18))), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(17.5), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(519), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(519), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.1199999749660492)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0xa7f1
    set_current_function("EV_04_06_02_BARRIER_BREAK")
    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(519), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(518), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(516), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(514), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(513), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(512), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions EV_04_06_02_BARRIER_BREAK

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", FLOAT(100.625))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", FLOAT(1.75))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("effect_stop", [INT(65535), INT(519), INT(0), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(18))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(17))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(518), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(16))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(517), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(15))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(516), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(14))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(515), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(13))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(514), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(12))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(513), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(11))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(512), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(10))), INT(180), INT(0), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(511), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(9))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(510), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(8))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(509), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(7))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(508), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(6))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(507), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(5))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(506), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(4))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(505), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(3))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(2))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(503), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), subtract(LoadVar("VAR_0"), multiply(LoadVar("VAR_1"), INT(1))), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(502), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3014), INT(-2), INT(0), INT(0), LoadVar("VAR_0"), INT(0), INT(180), INT(0), INT(1), INT(1), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(501), INT(0), FLOAT(0.0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0xb792
    set_current_function("EV_04_06_02")
    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(1022), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9259998798370361), UNDEF(0x0), FLOAT(0.2669999599456787), UNDEF(0x0), FLOAT(3.494999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.79999542236328), UNDEF(0x0), FLOAT(-20.199996948242188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(35.332000732421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'minigame/mini02_4', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'minigame/mini02_2c', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'minigame/mini02_2f', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'minigame/mini02_6', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), 'battle/cr5114_30_11', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), 'battle/cr5114_30_1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), 'battle/cr5114_30_2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), 'battle/cr5114_30_12', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), 'battle/cr5114_30_13', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), 'battle/cr5114_31_3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), 'battle/cr5114_31_5', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), 'event/ev3final__020', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), 'event/ev3final__021', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), 'event/ev3final__022', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'rob0000_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'equ0273', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), 'equ0273_ArmParts', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), 'equ0273_ArmParts', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40601), UNDEF(0x0), INT(3), UNDEF(0x0), 'SetGhost', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(101.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(502), UNDEF(0x0), INT(-7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(503), UNDEF(0x0), INT(-7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(21), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(10.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(21), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(10.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(31.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), 'action', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), 'action', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(1000), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2.674999237060547), UNDEF(0x0), FLOAT(63.220001220703125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), FLOAT(0.9579999446868896), UNDEF(0x0), FLOAT(1.1649999618530273), UNDEF(0x0), FLOAT(61.779998779296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), FLOAT(-0.9729998111724854), UNDEF(0x0), FLOAT(1.1319999694824219), UNDEF(0x0), FLOAT(61.72099304199219), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.184000015258789), UNDEF(0x0), FLOAT(0.45699989795684814), UNDEF(0x0), FLOAT(-7.029998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.0399999618530273), UNDEF(0x0), FLOAT(-95.16000366210938), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.368999481201172), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8929998874664307), UNDEF(0x0), FLOAT(0.6429998874664307), UNDEF(0x0), FLOAT(-6.333000183105469), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.559999465942383), UNDEF(0x0), FLOAT(-21.360000610351562), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.251999855041504), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.19199997186660767), UNDEF(0x0), FLOAT(0.5729999542236328), UNDEF(0x0), FLOAT(0.9099998474121094), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.000999927520752), UNDEF(0x0), FLOAT(0.5659999847412109), UNDEF(0x0), FLOAT(5.302000045776367), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3199996948242188), UNDEF(0x0), FLOAT(-42.602996826171875), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.251999855041504), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.44999885559082), UNDEF(0x0), FLOAT(0.6419999599456787), UNDEF(0x0), FLOAT(7.56199836730957), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.8849997520446777), UNDEF(0x0), FLOAT(-21.208999633789062), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4519996643066406), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8849997520446777), UNDEF(0x0), FLOAT(41.20899963378906), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.251999855041504), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.215999603271484), UNDEF(0x0), FLOAT(0.6309998035430908), UNDEF(0x0), FLOAT(13.009998321533203), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.531000137329102), UNDEF(0x0), FLOAT(0.43299996852874756), UNDEF(0x0), FLOAT(18.84600067138672), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(2492), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2000000), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(70100), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_06_02_AVATAR_MOVE', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.69999885559082), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(0.02499999850988388), UNDEF(0x0), FLOAT(0.4620000123977661), UNDEF(0x0), FLOAT(0.03999999165534973), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.125), UNDEF(0x0), FLOAT(-154.073974609375), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7889997959136963), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.022999994456768036), UNDEF(0x0), FLOAT(0.38499999046325684), UNDEF(0x0), FLOAT(0.010999999940395355), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.68499755859375), UNDEF(0x0), FLOAT(144.27398681640625), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.121999740600586), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.25899887084961), UNDEF(0x0), FLOAT(0.8509998321533203), UNDEF(0x0), FLOAT(32.946990966796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.2679996490478516), UNDEF(0x0), FLOAT(-157.02294921875), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0109996795654297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.334999084472656), UNDEF(0x0), FLOAT(0.6349999904632568), UNDEF(0x0), FLOAT(34.33599853515625), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.860999584197998), UNDEF(0x0), FLOAT(-160.94195556640625), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8969998359680176), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.157997131347656), UNDEF(0x0), FLOAT(0.5829999446868896), UNDEF(0x0), FLOAT(36.058990478515625), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.41600000858306885), UNDEF(0x0), FLOAT(-99.89498901367188), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9699997901916504), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0789999961853027), UNDEF(0x0), FLOAT(0.8459999561309814), UNDEF(0x0), FLOAT(36.748992919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.7769994735717773), UNDEF(0x0), FLOAT(172.49896240234375), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.001999855041504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.07199999690055847), UNDEF(0x0), FLOAT(0.622999906539917), UNDEF(0x0), FLOAT(36.84599304199219), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.3369998931884766), UNDEF(0x0), FLOAT(-178.5009765625), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0209999084472656), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6970000267028809), UNDEF(0x0), FLOAT(174.458984375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.472000122070312), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3089998960494995), UNDEF(0x0), FLOAT(0.6359999179840088), UNDEF(0x0), FLOAT(90.9949951171875), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5449998378753662), UNDEF(0x0), FLOAT(0.5769999027252197), UNDEF(0x0), FLOAT(100.07098388671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.776998519897461), UNDEF(0x0), FLOAT(36.058990478515625), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8439998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(38.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(59.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40601), UNDEF(0x0), INT(1), UNDEF(0x0), 'EV_04_06_02_BARRIER_CREATE', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1979999542236328), UNDEF(0x0), FLOAT(0.4419999122619629), UNDEF(0x0), FLOAT(74.41897583007812), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.1770000457763672), UNDEF(0x0), FLOAT(6.858999252319336), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2760000228881836), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.36399996280670166), UNDEF(0x0), FLOAT(0.20999997854232788), UNDEF(0x0), FLOAT(68.79098510742188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.6569995880126953), UNDEF(0x0), FLOAT(-8.900997161865234), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2329998016357422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.26899993419647217), UNDEF(0x0), FLOAT(0.5319998264312744), UNDEF(0x0), FLOAT(66.98098754882812), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.656997680664062), UNDEF(0x0), FLOAT(-14.500999450683594), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9639997482299805), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(66.5), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(41627), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(1.4499998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39493), UNDEF(0x0), '<C1>Elegance is a lost art, it seems.', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.018999993801116943), UNDEF(0x0), FLOAT(0.7179999351501465), UNDEF(0x0), FLOAT(66.5469970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.256999969482422), UNDEF(0x0), FLOAT(-136.30096435546875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2199997901916504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.019999995827674866), UNDEF(0x0), FLOAT(0.6619999408721924), UNDEF(0x0), FLOAT(66.56597900390625), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.176998138427734), UNDEF(0x0), FLOAT(-154.98095703125), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3789997100830078), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMgHackingOperation', UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41236), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40601), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39494), UNDEF(0x0), '<C1>Your turn, Pater-Mater!', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'Pater-Mater', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39495), UNDEF(0x0), '<C1>As you command, Renne!', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0059999991208314896), UNDEF(0x0), FLOAT(0.6949999332427979), UNDEF(0x0), FLOAT(66.44198608398438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.729995727539062), UNDEF(0x0), FLOAT(-179.7769775390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7789998054504395), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0019999993965029716), UNDEF(0x0), FLOAT(0.6979999542236328), UNDEF(0x0), FLOAT(63.40599060058594), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.689998626708984), UNDEF(0x0), FLOAT(-180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.50600004196167), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41529), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41569), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(522), UNDEF(0x0), INT(40602), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.1199999749660492), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(523), UNDEF(0x0), INT(40602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(524), UNDEF(0x0), INT(40602), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.4569997787475586), UNDEF(0x0), FLOAT(0.125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41083), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.278999924659729), UNDEF(0x0), FLOAT(0.5469999313354492), UNDEF(0x0), FLOAT(64.11297607421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.4270000457763672), UNDEF(0x0), FLOAT(0.1029999852180481), UNDEF(0x0), FLOAT(67.17498779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0599999874830246), UNDEF(0x0), FLOAT(1.0980000495910645), UNDEF(0x0), FLOAT(64.2039794921875), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(524), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), 'action', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), 'action', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41247), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(525), UNDEF(0x0), INT(40602), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.1199999749660492), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), INT(526), UNDEF(0x0), INT(40603), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), INT(527), UNDEF(0x0), INT(40604), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(526), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(527), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(526), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(527), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41178), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), INT(520), UNDEF(0x0), INT(40603), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.1809999942779541), UNDEF(0x0), FLOAT(3.0380001068115234), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), INT(521), UNDEF(0x0), INT(40604), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.1809999942779541), UNDEF(0x0), FLOAT(3.0380001068115234), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41172), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41268), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(522), UNDEF(0x0), INT(40603), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.1809999942779541), UNDEF(0x0), FLOAT(3.0380001068115234), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(523), UNDEF(0x0), INT(40604), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.1809999942779541), UNDEF(0x0), FLOAT(3.0380001068115234), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(400.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3659999370574951), UNDEF(0x0), FLOAT(1.0799999237060547), UNDEF(0x0), FLOAT(69.573974609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.203000068664551), UNDEF(0x0), FLOAT(0.17299997806549072), UNDEF(0x0), FLOAT(66.2239990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.7989997863769531), UNDEF(0x0), FLOAT(0.38399994373321533), UNDEF(0x0), FLOAT(70.614990234375), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.5909996032714844), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(66.60198974609375), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(300), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(520), UNDEF(0x0), INT(40603), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.1809999942779541), UNDEF(0x0), FLOAT(3.0380001068115234), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(521), UNDEF(0x0), INT(40604), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.1809999942779541), UNDEF(0x0), FLOAT(3.0380001068115234), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40602), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_06_02_BARRIER_BREAK', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(41268), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(101.5), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0009999996982514858), UNDEF(0x0), FLOAT(0.7179999351501465), UNDEF(0x0), FLOAT(75.010986328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.529998779296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6040000915527344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.006999999284744263), UNDEF(0x0), FLOAT(0.5419998168945312), UNDEF(0x0), FLOAT(99.69699096679688), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.229999542236328), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3459997177124023), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41088), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.3799999952316284), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-3.1999998092651367), UNDEF(0x0), FLOAT(216.08099365234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1409997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-1.799999713897705), UNDEF(0x0), FLOAT(146.281005859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(43063), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMgHackingGoal', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_06_02

    CallFunction("EVENT_BEGIN", [INT(1022)])
    CallFunction("camera_lookat", [FLOAT(0.9259998798370361), FLOAT(0.2669999599456787), FLOAT(3.494999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(23.79999542236328), FLOAT(-20.199996948242188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(35.332000732421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'minigame/mini02_4', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'minigame/mini02_2c', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'minigame/mini02_2f', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3004), 'minigame/mini02_6', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3005), 'battle/cr5114_30_11', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3006), 'battle/cr5114_30_1', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3007), 'battle/cr5114_30_2', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3008), 'battle/cr5114_30_12', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3009), 'battle/cr5114_30_13', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3010), 'battle/cr5114_31_3', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3011), 'battle/cr5114_31_5', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3012), 'event/ev3final__020', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3013), 'event/ev3final__021', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3014), 'event/ev3final__022', INT(1)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    CallFunction("chr_create", [INT(40601), 'rob0000_c02', '', INT(0)])
    CallFunction("chr_create", [INT(40602), 'equ0273', '', INT(0)])
    CallFunction("chr_create", [INT(40603), 'equ0273_ArmParts', '', INT(0)])
    CallFunction("chr_create", [INT(40604), 'equ0273_ArmParts', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(19), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40601), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40602), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40603), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40604), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(19), INT(2)])
    CallFunction("chr_set_flag", [INT(40601), INT(8)])
    Command("SetAnimation", [INT(40601), INT(3), 'SetGhost'])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(-2), FLOAT(0.0), FLOAT(0.0), FLOAT(101.5), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(502), INT(-7), INT(0), INT(7), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(503), INT(-7), INT(0), INT(21), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(504), FLOAT(10.5), INT(0), INT(21), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(505), FLOAT(10.5), INT(0), FLOAT(31.5), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(506), INT(0), INT(0), INT(35), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("chr_set_flag", [INT(40602), INT(8)])
    CallFunction("chr_set_flag", [INT(40603), INT(8)])
    CallFunction("chr_set_flag", [INT(40604), INT(8)])
    CallFunction("chr_play_animeclip", [INT(40603), 'action', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40604), 'action', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_create_joint_controller", [INT(40602), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40603), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40604), 'world'])
    CallFunction("chr_set_joint_scl", [INT(40602), 'world', FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40603), 'world', FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40604), 'world', FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40602), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40603), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40604), INT(0), FLOAT(0.0), INT(0)])
    Command("SetAnimation", [INT(40601), INT(2), 'AniRun', INT(0)])
    CallFunction("screen_blur_set_camera", [INT(1000), FLOAT(0.8999998569488525), FLOAT(1.0), FLOAT(10.0), INT(1), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [INT(40601), FLOAT(3.5), FLOAT(0.2999999523162842), FLOAT(-7.0), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(40602), FLOAT(0.0), FLOAT(-2.674999237060547), FLOAT(63.220001220703125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40603), FLOAT(0.9579999446868896), FLOAT(1.1649999618530273), FLOAT(61.779998779296875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40604), FLOAT(-0.9729998111724854), FLOAT(1.1319999694824219), FLOAT(61.72099304199219), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_OFF", [])
    CallFunction("camera_keyframe_set", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.184000015258789), FLOAT(0.45699989795684814), FLOAT(-7.029998779296875), INT(0), INT(6), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.0399999618530273), FLOAT(-95.16000366210938), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.368999481201172), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.8929998874664307), FLOAT(0.6429998874664307), FLOAT(-6.333000183105469), FLOAT(1.0999999046325684), INT(7), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.559999465942383), FLOAT(-21.360000610351562), FLOAT(3.0), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.251999855041504), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.19199997186660767), FLOAT(0.5729999542236328), FLOAT(0.9099998474121094), FLOAT(1.0999999046325684), INT(6), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.000999927520752), FLOAT(0.5659999847412109), FLOAT(5.302000045776367), FLOAT(0.7999999523162842), INT(6), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.3199996948242188), FLOAT(-42.602996826171875), FLOAT(-2.0), FLOAT(1.1999998092651367), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.251999855041504), FLOAT(1.1999998092651367), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-4.44999885559082), FLOAT(0.6419999599456787), FLOAT(7.56199836730957), FLOAT(0.7999999523162842), INT(6), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.8849997520446777), FLOAT(-21.208999633789062), FLOAT(0.0), FLOAT(0.5999999046325684), INT(6), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4519996643066406), FLOAT(0.5999999046325684), INT(6), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.8849997520446777), FLOAT(41.20899963378906), FLOAT(3.0), FLOAT(2.5), INT(6), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.251999855041504), FLOAT(2.5), INT(6), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-7.215999603271484), FLOAT(0.6309998035430908), FLOAT(13.009998321533203), FLOAT(1.0999999046325684), INT(6), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-6.531000137329102), FLOAT(0.43299996852874756), FLOAT(18.84600067138672), FLOAT(1.299999713897705), INT(7), INT(-1)])
    CallFunction("camera_keyframe_start", [INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(2492), INT(2), INT(0), FLOAT(0.0), INT(2000000), INT(0), INT(244)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(70100)])
    Command("Cmd_system_03", [INT(40601), INT(0), 'EV_04_06_02_AVATAR_MOVE'])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(5.69999885559082)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_follow_chr", [INT(40601), FLOAT(0.02499999850988388), FLOAT(0.4620000123977661), FLOAT(0.03999999165534973), '', INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.125), FLOAT(-154.073974609375), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7889997959136963), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_follow_chr_offset", [FLOAT(0.022999994456768036), FLOAT(0.38499999046325684), FLOAT(0.010999999940395355), FLOAT(3.0), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.68499755859375), FLOAT(144.27398681640625), FLOAT(2.0), FLOAT(3.0), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.121999740600586), FLOAT(3.0), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_follow_chr_reset", [INT(-1)])
    CallFunction("camera_keyframe_set", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(10.25899887084961), FLOAT(0.8509998321533203), FLOAT(32.946990966796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.2679996490478516), FLOAT(-157.02294921875), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0109996795654297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(10.334999084472656), FLOAT(0.6349999904632568), FLOAT(34.33599853515625), FLOAT(0.8999998569488525), INT(7), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.860999584197998), FLOAT(-160.94195556640625), FLOAT(2.0), FLOAT(0.8999998569488525), INT(7), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8969998359680176), FLOAT(0.8999998569488525), INT(7), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.157997131347656), FLOAT(0.5829999446868896), FLOAT(36.058990478515625), FLOAT(1.1999998092651367), INT(6), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.41600000858306885), FLOAT(-99.89498901367188), FLOAT(2.0), FLOAT(1.1999998092651367), INT(6), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9699997901916504), FLOAT(1.1999998092651367), INT(6), INT(-1)])
    CallFunction("camera_keyframe_start", [INT(-1)])
    CallFunction("wait", [FLOAT(2.1999998092651367)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.0789999961853027), FLOAT(0.8459999561309814), FLOAT(36.748992919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.7769994735717773), FLOAT(172.49896240234375), FLOAT(-1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.001999855041504), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.07199999690055847), FLOAT(0.622999906539917), FLOAT(36.84599304199219), FLOAT(0.7999999523162842), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.3369998931884766), FLOAT(-178.5009765625), FLOAT(-1.0), FLOAT(0.5999999046325684), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0209999084472656), FLOAT(0.5999999046325684), INT(2), INT(-1)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("camera_rotate", [FLOAT(-0.6970000267028809), FLOAT(174.458984375), FLOAT(3.0), INT(2), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(11.472000122070312), INT(2), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(2), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.3089998960494995), FLOAT(0.6359999179840088), FLOAT(90.9949951171875), FLOAT(1.6999998092651367), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(-0.5449998378753662), FLOAT(0.5769999027252197), FLOAT(100.07098388671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.776998519897461), FLOAT(36.058990478515625), FLOAT(-1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8439998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(38.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), FLOAT(0.6999998092651367), INT(2), INT(-1)])
    CallFunction("chr_stop_move", [INT(40601), INT(0)])
    CallFunction("chr_set_pos", [INT(40601), FLOAT(-0.0), FLOAT(0.2999999523162842), FLOAT(59.5), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40601), INT(1), 'EV_04_06_02_BARRIER_CREATE'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-0.1979999542236328), FLOAT(0.4419999122619629), FLOAT(74.41897583007812), FLOAT(2.5), INT(1), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.1770000457763672), FLOAT(6.858999252319336), FLOAT(3.0), FLOAT(2.5), INT(1), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.2760000228881836), FLOAT(2.5), INT(1), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.36399996280670166), FLOAT(0.20999997854232788), FLOAT(68.79098510742188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.6569995880126953), FLOAT(-8.900997161865234), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2329998016357422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.26899993419647217), FLOAT(0.5319998264312744), FLOAT(66.98098754882812), INT(1), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.656997680664062), FLOAT(-14.500999450683594), FLOAT(3.0), INT(1), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9639997482299805), INT(1), INT(2), INT(-1)])
    CallFunction("chr_move_to", [INT(40601), FLOAT(0.0), FLOAT(0.2999999523162842), FLOAT(66.5), FLOAT(7.0), INT(2), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_easing", [INT(40601), INT(0), FLOAT(0.5)])
    CallFunction("chr_wait_move", [INT(40601)])
    CallFunction("sound_stop_se", [INT(41627), FLOAT(0.5)])
    CallFunction("CHR_CUTIN_RD", [INT(10), INT(19), FLOAT(1.4499998092651367), FLOAT(0.0), INT(190), INT(2)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(19), '<#E_8#M_0#B_0>', INT(11), INT(39493), '<C1>A elegância parece ser uma arte perdida.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.018999993801116943), FLOAT(0.7179999351501465), FLOAT(66.5469970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.256999969482422), FLOAT(-136.30096435546875), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2199997901916504), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.019999995827674866), FLOAT(0.6619999408721924), FLOAT(66.56597900390625), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.176998138427734), FLOAT(-154.98095703125), FLOAT(-3.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3789997100830078), INT(15), INT(2), INT(-1)])
    CallFunction("screen_blur_end", [INT(0), INT(0)])
    Command("SetAnimation", [INT(40601), INT(2), 'AniMgHackingOperation', FLOAT(0.5999999046325684), FLOAT(1.0), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(40601), INT(3), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(40601), FLOAT(1.5), INT(0)])
    CallFunction("sound_play_se", [INT(41236), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3012), INT(500), INT(40601), FLOAT(0.0), FLOAT(0.1499999761581421), FLOAT(0.0), FLOAT(0.0), FLOAT(180.0), FLOAT(0.0), FLOAT(2.0), FLOAT(2.0), FLOAT(2.0), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(19), '<#E_2#M_0#B_0>', INT(11), INT(39494), '<C1>Sua vez, Pater-Mater!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(40601), 'Pater-Mater'])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(39495), '<C1>Como ordenar, Renne!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40601), ''])
    CallFunction("ui_close_cutin", [INT(10), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-0.0059999991208314896), FLOAT(0.6949999332427979), FLOAT(66.44198608398438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.729995727539062), FLOAT(-179.7769775390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7789998054504395), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.0019999993965029716), FLOAT(0.6979999542236328), FLOAT(63.40599060058594), INT(2), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.689998626708984), FLOAT(-180.0), FLOAT(-0.0), INT(2), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.50600004196167), INT(2), INT(3), INT(-1)])
    Command("SetAnimation", [INT(40601), INT(2), 'AniWait', FLOAT(0.7999999523162842), FLOAT(1.0), INT(1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41529), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41569), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(522), INT(40602), INT(0), FLOAT(-0.1199999749660492), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), divide(FLOAT(1.299999713897705), FLOAT(1.799999713897705)), divide(FLOAT(1.299999713897705), FLOAT(1.799999713897705)), divide(FLOAT(1.299999713897705), FLOAT(1.799999713897705)), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3006), INT(523), INT(40602), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(524), INT(40602), INT(0), FLOAT(3.4569997787475586), FLOAT(0.125), INT(0), INT(0), INT(0), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(522), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41083), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_stealth", [INT(40602), FLOAT(0.5), FLOAT(0.5), INT(0)])
    CallFunction("chr_set_alpha", [INT(40602), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.278999924659729), FLOAT(0.5469999313354492), FLOAT(64.11297607421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-1.4270000457763672), FLOAT(0.1029999852180481), FLOAT(67.17498779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.0599999874830246), FLOAT(1.0980000495910645), FLOAT(64.2039794921875), INT(2), INT(2), INT(-1)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(522), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(523), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(524), INT(0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(40603), 'action', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40604), 'action', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("CHR_ERASE", [INT(40601)])
    CallFunction("sound_play_se", [INT(41247), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(525), INT(40602), INT(0), FLOAT(-0.1199999749660492), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), divide(FLOAT(1.299999713897705), FLOAT(1.799999713897705)), divide(FLOAT(1.299999713897705), FLOAT(1.799999713897705)), divide(FLOAT(1.299999713897705), FLOAT(1.799999713897705)), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3009), INT(526), INT(40603), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), divide(FLOAT(1.299999713897705), FLOAT(1.799999713897705)), divide(FLOAT(1.299999713897705), FLOAT(1.799999713897705)), divide(FLOAT(1.299999713897705), FLOAT(1.799999713897705)), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3009), INT(527), INT(40604), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), divide(FLOAT(1.299999713897705), FLOAT(1.799999713897705)), divide(FLOAT(1.299999713897705), FLOAT(1.799999713897705)), divide(FLOAT(1.299999713897705), FLOAT(1.799999713897705)), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(526), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(527), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(526), INT(1), FLOAT(0.5), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(527), INT(1), FLOAT(0.5), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_stealth", [INT(40603), FLOAT(0.5), FLOAT(0.5), INT(0)])
    CallFunction("chr_set_stealth", [INT(40604), FLOAT(0.5), FLOAT(0.5), INT(0)])
    CallFunction("chr_set_alpha", [INT(40603), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40604), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_play_se", [INT(41178), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3010), INT(520), INT(40603), FLOAT(-0.0), FLOAT(-0.1809999942779541), FLOAT(3.0380001068115234), INT(1), INT(1), INT(1), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3010), INT(521), INT(40604), FLOAT(-0.0), FLOAT(-0.1809999942779541), FLOAT(3.0380001068115234), INT(1), INT(1), INT(1), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_play_se", [INT(41172), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41268), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41050), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3011), INT(522), INT(40603), FLOAT(-0.0), FLOAT(-0.1809999942779541), FLOAT(3.0380001068115234), INT(1), INT(1), INT(1), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3011), INT(523), INT(40604), FLOAT(-0.0), FLOAT(-0.1809999942779541), FLOAT(3.0380001068115234), INT(1), INT(1), INT(1), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), FLOAT(0.0), '', INT(3)])
    CallFunction("camera_vibrate", [FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(200), FLOAT(1.0), FLOAT(400.0), FLOAT(1.0), FLOAT(0.09999999403953552), FLOAT(0.5), FLOAT(0.19999998807907104), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-0.3659999370574951), FLOAT(1.0799999237060547), FLOAT(69.573974609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-3.203000068664551), FLOAT(0.17299997806549072), FLOAT(66.2239990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.7989997863769531), FLOAT(0.38399994373321533), FLOAT(70.614990234375), FLOAT(1.5), INT(2), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-3.5909996032714844), FLOAT(-0.008999999612569809), FLOAT(66.60198974609375), FLOAT(1.5), INT(2), INT(-1)])
    CallFunction("screen_blur_end", [INT(0), INT(0)])
    CallFunction("camera_vibrate", [INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(520), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(521), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(522), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(523), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("camera_vibrate", [FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(1.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(300), FLOAT(1.0), FLOAT(300.0), FLOAT(1.0), FLOAT(0.09999999403953552), FLOAT(1.0), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3011), INT(520), INT(40603), FLOAT(-0.0), FLOAT(-0.1809999942779541), FLOAT(3.0380001068115234), INT(1), INT(1), INT(1), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.7999999523162842), FLOAT(1.799999713897705)), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3011), INT(521), INT(40604), FLOAT(-0.0), FLOAT(-0.1809999942779541), FLOAT(3.0380001068115234), INT(1), INT(1), INT(1), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.6999998092651367), FLOAT(1.799999713897705)), divide(FLOAT(0.7999999523162842), FLOAT(1.799999713897705)), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_system_03", [INT(40602), INT(0), 'EV_04_06_02_BARRIER_BREAK'])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_stop_se", [INT(41268), INT(2)])
    CallFunction("effect_set_alpha", [INT(65535), INT(520), INT(0), FLOAT(1.1999998092651367), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(521), INT(0), FLOAT(1.1999998092651367), INT(0)])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    CallFunction("CHR_SHOW", [INT(40601)])
    CallFunction("CHR_ERASE", [INT(40602)])
    CallFunction("CHR_ERASE", [INT(40603)])
    CallFunction("CHR_ERASE", [INT(40604)])
    CallFunction("chr_move_to", [INT(40601), FLOAT(0.0), FLOAT(0.2999999523162842), FLOAT(101.5), FLOAT(7.0), INT(2), or1(INT(67108864), INT(4194304))])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.0009999996982514858), FLOAT(0.7179999351501465), FLOAT(75.010986328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(23.529998779296875), FLOAT(0.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.6040000915527344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.006999999284744263), FLOAT(0.5419998168945312), FLOAT(99.69699096679688), FLOAT(4.0), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.229999542236328), FLOAT(0.0), FLOAT(-0.0), FLOAT(4.0), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3459997177124023), FLOAT(4.0), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), FLOAT(4.0), INT(2), INT(-1)])
    CallFunction("chr_set_flag", [INT(40601), INT(16)])
    CallFunction("wait", [INT(3)])
    CallFunction("sound_play_se", [INT(41088), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat_chr2", [INT(40601), '', FLOAT(0.0), FLOAT(0.3799999952316284), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(40601), FLOAT(-3.1999998092651367), FLOAT(216.08099365234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1409997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(40601), FLOAT(-1.799999713897705), FLOAT(146.281005859375), FLOAT(-0.0), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(43063), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(40601), INT(2), 'AniMgHackingGoal'])
    CallFunction("wait", [INT(3)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xebc9
    set_current_function("EV_04_06_02_END")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_06_02_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()