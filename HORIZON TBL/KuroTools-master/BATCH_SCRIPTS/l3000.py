from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "l3000",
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
	name= "CHR_HEAD_YES",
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
	name= "CROSS_FADE",
	input_args  = [UNDEF(0x9)],
	output_args = [FLOAT(0.25)],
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
	name= "EMO_BIKHATE",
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
	name= "EMO_TEN",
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
	name= "EV_02B_00_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_02B_00_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_02B_00_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_02B_00_01_END",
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
	name= "Insa_08c",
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
	name= "MAPOBJ_DISABLE",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "MAPOBJ_ENABLE",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "MoveCar_L3000_02B_00_01",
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
	name= "PARTY_ANI_ARMED",
	input_args  = [UNDEF(0x9)],
	output_args = [FLOAT(0.04999999701976776)],
	b0= 0x1,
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
	name= "QSK301_04_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSK301_04_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSK301_04_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSK301_04_01_END",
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
	name= "StartMapLoop",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "StopMapLoop",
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
	name= "chr_is_exist",
	input_args  = [UNDEF(0x1)],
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
	name= "chr_set_pointlight_enable",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0xa)],
	output_args = [''],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_pointlight_param",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_show_emotion",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), INT(0)],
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
	name= "chr_turn_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(3)],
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
	name= "chr_wait_turn",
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
	name= "map_obj_reset_flag",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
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
	name= "map_reset_loop_move",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_particle_fog_alpha",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_particle_fog_enable",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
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
	name= "mes_effect_close_wait",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_effect_coordinate",
	input_args  = [UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(-1), FLOAT(2.0)],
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
	name= "party_is_join",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "set_flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_battle_bgmset",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0xddc8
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
#original file addr: 0xddda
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
#original file addr: 0xddf0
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
#original file addr: 0xde06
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
#original file addr: 0xde30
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
#original file addr: 0xde4b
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
#original file addr: 0xde66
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
#original file addr: 0xde8b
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
#original file addr: 0xdeab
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
#original file addr: 0xdec6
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
#original file addr: 0xdefa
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
#original file addr: 0xdf10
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
#original file addr: 0xdf2b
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
#original file addr: 0xdf55
    set_current_function("chr_wait_turn")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_turn

    Command("Cmd_characters_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xdf6b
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
#original file addr: 0xdf9f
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
#original file addr: 0xdfc4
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
#original file addr: 0xdfee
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
#original file addr: 0xe01d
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
#original file addr: 0xe04c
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
#original file addr: 0xe07b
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
#original file addr: 0xe0a0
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
#original file addr: 0xe0c5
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
#original file addr: 0xe0e0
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
#original file addr: 0xe105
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
#original file addr: 0xe12a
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
#original file addr: 0xe140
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
#original file addr: 0xe14d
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
#original file addr: 0xe16d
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
#original file addr: 0xe1a6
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
#original file addr: 0xe1c1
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
#original file addr: 0xe1e1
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
#original file addr: 0xe201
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
#original file addr: 0xe217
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
#original file addr: 0xe22d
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
#original file addr: 0xe23a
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
#original file addr: 0xe250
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
#original file addr: 0xe26b
    set_current_function("map_reset_loop_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(31), UNDEF(0x0)],
    )

#Instructions map_reset_loop_move

    Command("Cmd_map_1F", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe278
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
#original file addr: 0xe293
    set_current_function("map_obj_reset_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(36), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_reset_flag

    Command("Cmd_map_24", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe2ae
    set_current_function("map_set_particle_fog_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(53), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_particle_fog_enable

    Command("Cmd_map_35", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe2c9
    set_current_function("map_set_particle_fog_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(54), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_particle_fog_alpha

    Command("Cmd_map_36", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe2ee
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
#original file addr: 0xe309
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
#original file addr: 0xe32e
    set_current_function("chr_set_pointlight_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(50), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_pointlight_enable

    Command("Cmd_characters_32", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe34e
    set_current_function("chr_set_pointlight_param")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(51), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_pointlight_param

    Command("Cmd_characters_33", [LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_13", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe3a0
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
#original file addr: 0xe3bb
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
#original file addr: 0xe3e5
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
#original file addr: 0xe40a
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
#original file addr: 0xe425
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
#original file addr: 0xe459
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
#original file addr: 0xe46f
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe4ae
    set_current_function("EMO_BIKHATE")
    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKHATE

    CallFunction("chr_show_emotion", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe4ed
    set_current_function("EMO_TEN")
    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_TEN

    CallFunction("chr_show_emotion", [INT(26), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe52c
    set_current_function("EMO_WAIT")
    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_WAIT

    CallFunction("chr_wait_emotion", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe54b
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
#original file addr: 0xe57a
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
#original file addr: 0xe58c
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
#original file addr: 0xe5a3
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
#original file addr: 0xe5be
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
#original file addr: 0xe5fc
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
#original file addr: 0xe61c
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
#original file addr: 0xe63b
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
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
#original file addr: 0xe69c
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
#original file addr: 0xe6b4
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
#original file addr: 0xe6d8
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
#original file addr: 0xe6e5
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
#original file addr: 0xe6f2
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
#original file addr: 0xe712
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
#original file addr: 0xe72d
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
#original file addr: 0xe73a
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
#original file addr: 0xe750
    set_current_function("mes_effect_coordinate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_effect_coordinate

    Command("Cmd_text_0E", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe770
    set_current_function("mes_effect_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

#Instructions mes_effect_close_wait

    Command("Cmd_text_0F", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe77d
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
#original file addr: 0xe7a2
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
#original file addr: 0xe7c2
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
#original file addr: 0xe7f1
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
#original file addr: 0xe816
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
#original file addr: 0xe85e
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
#original file addr: 0xe8b5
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
#original file addr: 0xe8df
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
#original file addr: 0xe8fa
    set_current_function("sound_play_battle_bgmset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(42), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_battle_bgmset

    Command("Cmd_sound_2A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe91f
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
#original file addr: 0xe95f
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
#original file addr: 0xe993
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
#original file addr: 0xe9a9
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
#original file addr: 0xe9ce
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
#original file addr: 0xe9f8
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
#original file addr: 0xea22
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
#original file addr: 0xea3d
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
#original file addr: 0xea76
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
#original file addr: 0xea8c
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
#original file addr: 0xeab1
    set_current_function("CROSS_FADE")
    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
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
#original file addr: 0xeaf1
    set_current_function("CHR_HEAD_YES")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'system.FC_Headyes', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_HEAD_YES

    Command("Cmd_system_03", [LoadVar("PARAM_4"), INT(0), 'system.FC_Headyes', LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xeb27
    set_current_function("PARTY_ANI_ARMED")
    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(107), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(13), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(149), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions PARTY_ANI_ARMED

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_0", or2(TopVar("VAR_1"), LoadResult(0)))
    Command("SetAnimation", [INT(0), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_0")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_1", or2(TopVar("VAR_1"), LoadResult(0)))
    Command("SetAnimation", [INT(15), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_1")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_2", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_2")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_3", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_3")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_4", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_4")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_5", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_5")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_6", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_6")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_7", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_7")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_8", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_8")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_9", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_9")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_10", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(9), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_10")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_11", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_11")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_12", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_12")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_13", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_13")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_14", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(107), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_14")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_15", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_15")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_16", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(13), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_16")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_17", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(7), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_17")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_18", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(14), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_18")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_19", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(112), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_19")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_20", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_20")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_21", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_21")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_22", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_22")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_23", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_23")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_24", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(149), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_24")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_25", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_25")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_26", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(152), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_26")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_27", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_27")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_28", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_28")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_29", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_29")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_30", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_30")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_31", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_31")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfa0a
    set_current_function("CHR_SHOW")
    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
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
#original file addr: 0xfa49
    set_current_function("CHR_ERASE")
    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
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
#original file addr: 0xfa88
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfaca
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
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
#original file addr: 0xfbb5
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfbe5
    set_current_function("MAPOBJ_DISABLE")
    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2048), UNDEF(0x0)],
    )

#Instructions MAPOBJ_DISABLE

    CallFunction("map_obj_set_flag", [LoadVar("PARAM_0"), INT(2048)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfc0a
    set_current_function("MAPOBJ_ENABLE")
    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2048), UNDEF(0x0)],
    )

#Instructions MAPOBJ_ENABLE

    CallFunction("map_obj_reset_flag", [LoadVar("PARAM_0"), INT(2048)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfc2f
    set_current_function("EFFECT_PLAY_ATTACH")
    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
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
#original file addr: 0xfcc6
    set_current_function("Init")
    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = ['t_mon_l3000', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Init

    CallFunction("map_load_mons_table", ['t_mon_l3000'])
    CallFunction("StartMapLoop", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfcf3
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfd29
    set_current_function("StartMapLoop")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

#Instructions StartMapLoop

    CallFunction("map_start_loop_move", [FLOAT(-20.0), FLOAT(0.5)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfd4d
    set_current_function("StopMapLoop")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions StopMapLoop

    CallFunction("map_reset_loop_move", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfd65
    set_current_function("LPST_setting")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_32", LoadResult(0))

    Label("Loc_32")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfd8a
    set_current_function("OBJECT_setting")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['storm_02B_00_01', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(34744), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(34745), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['storm_02B_00_01', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(34744), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(34745), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions OBJECT_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_33", LoadResult(0))
    CallFunction("map_set_particle_fog_enable", ['storm_02B_00_01', INT(0)])
    CallFunction("flag", [INT(34744)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(34745)])
    JumpWhenFalse("Loc_33", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("StopMapLoop", [])

    Label("Loc_33")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfe0e
    set_current_function("MoveCar_L3000_02B_00_01")
    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar041', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), 'vcar062', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0), 'vcar022', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0), 'vcar062', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40863), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40864), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40865), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40866), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40867), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40870), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40871), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

#Instructions MoveCar_L3000_02B_00_01

    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar041', '', INT(0)])
    CallFunction("chr_create", [INT(40864), 'vcar062', '', INT(0)])
    CallFunction("chr_create", [INT(40865), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40866), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40867), 'vcar022', '', INT(0)])
    CallFunction("chr_create", [INT(40870), 'vcar062', '', INT(0)])
    CallFunction("chr_create", [INT(40871), 'vcar021', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40864), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40865), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40866), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40867), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40870), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40871), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(40862), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40863), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40864), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.6999998092651367)])
    Command("Cmd_system_03", [INT(40865), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40866), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(40867), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.7999999523162842)])
    Command("Cmd_system_03", [INT(40870), INT(0), 'system.MoveCar_2_2_Lane', INT(4), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40871), INT(0), 'system.MoveCar_2_2_Lane', INT(4), FLOAT(0.8999998569488525)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1019b
    set_current_function("EV_02B_00_00")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_02B_00_00

    CallFunction("EVENT_BEGIN", [INT(400)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10216
    set_current_function("EV_02B_00_00_END")
    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(2453), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EventSkipSound', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = ['insa_08', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_02B_00_00_END

    CallFunction("SOUND_PLAY_BGM", [INT(2453), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("event_reset_allskip", [])
    CallFunctionFromAnotherScript("sound", "EventSkipSound", [])
    CallFunction("movie_play", ['insa_08', INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("movie_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1033f
    set_current_function("EV_02B_00_01")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(401), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.315999984741211), UNDEF(0x0), FLOAT(5.685998916625977), UNDEF(0x0), FLOAT(2.234999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.08199691772461), UNDEF(0x0), FLOAT(1.246999740600586), UNDEF(0x0), FLOAT(-6.281000137329102), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_2b01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'svis3_2b03', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'svis3_2b03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'svis3_2b03_02', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'svis3_2b04', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3chapter02b__00', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vcar035', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), INT(24), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), INT(173), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(-0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(1.9829998016357422), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'walk', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55210', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['storm_02B_00_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = ['storm_02B_00_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = ['t2010', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(1100), UNDEF(0x0), INT(600), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(13), UNDEF(0x0), INT(500), UNDEF(0x0), 'July 9th, 1209, 2:10PM', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8020000457763672), UNDEF(0x0), FLOAT(0.13799995183944702), UNDEF(0x0), FLOAT(-0.43999993801116943), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[M]#M_G#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'pvis_l3000', UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8959999084472656), UNDEF(0x0), FLOAT(0.5039999485015869), UNDEF(0x0), FLOAT(1.2939996719360352), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9039993286132812), UNDEF(0x0), FLOAT(-134.9949951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5959997177124023), UNDEF(0x0), FLOAT(0.5109999179840088), UNDEF(0x0), FLOAT(-0.2619999647140503), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.737998962402344), UNDEF(0x0), FLOAT(-110.46798706054688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.218999862670898), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'walk2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.168999671936035), UNDEF(0x0), FLOAT(0.9199998378753662), UNDEF(0x0), FLOAT(-0.21399998664855957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1279993057250977), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(-0.20299994945526123), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.538999557495117), UNDEF(0x0), FLOAT(-122.80899047851562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8190000057220459), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[M]#M_2#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32701), UNDEF(0x0), 'Hmph. Unbelievable!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32702), UNDEF(0x0), 'I finally get a chance to visit Liberl and Elsaim, and I', UNDEF(0x0), INT(10), UNDEF(0x0), "can't even try any of the food?!", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32703), UNDEF(0x0), "You could've at least let me buy a few souvenirs!", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B[4]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32704), UNDEF(0x0), 'Well, unfortunately, we were running short on time.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32705), UNDEF(0x0), 'Now, if we had been traveling through Crossbell or', UNDEF(0x0), INT(10), UNDEF(0x0), 'Langport, it would have been a different story.', UNDEF(0x0), INT(10), UNDEF(0x0), 'But, alas.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9869999885559082), UNDEF(0x0), FLOAT(1.0399999618530273), UNDEF(0x0), FLOAT(-0.5690000057220459), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.21199995279312134), UNDEF(0x0), FLOAT(-165.98895263671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7519998550415039), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32706), UNDEF(0x0), "Personally, I'm glad we're makin' haste. Best to steer", UNDEF(0x0), INT(10), UNDEF(0x0), "clear of trouble, y'know?", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32707), UNDEF(0x0), "Can't say I ever imagined us entering the city like", UNDEF(0x0), INT(10), UNDEF(0x0), 'this, though...', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6389999389648438), UNDEF(0x0), FLOAT(1.1599998474121094), UNDEF(0x0), FLOAT(-0.3789999485015869), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.644998550415039), UNDEF(0x0), FLOAT(-167.40399169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7519998550415039), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32708), UNDEF(0x0), 'Travel by car is the optimal method of transportation', UNDEF(0x0), INT(10), UNDEF(0x0), 'in the Republic. Especially if we wish to remain', UNDEF(0x0), INT(10), UNDEF(0x0), 'undetected.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32709), UNDEF(0x0), 'A truth Dingo taught me, as a matter of fact.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32710), UNDEF(0x0), 'That so...?', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.165999412536621), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(-0.5449998378753662), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3559999465942383), UNDEF(0x0), FLOAT(168.37799072265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9729998111724854), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.11599999666213989), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32711), UNDEF(0x0), 'Oh? Were you familiar with him as well?', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32712), UNDEF(0x0), 'That I was. Used to work some under-the-table jobs', UNDEF(0x0), INT(10), UNDEF(0x0), 'with him, actually. He was the one who introduced', UNDEF(0x0), INT(10), UNDEF(0x0), 'me to Arkride.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32713), UNDEF(0x0), "We got along pretty well, I'd say—on account of us", UNDEF(0x0), INT(10), UNDEF(0x0), 'being the same age and all. Heck, we even shared a', UNDEF(0x0), INT(10), UNDEF(0x0), 'few drinks together.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_2#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32714), UNDEF(0x0), 'Heard about what happened to him last November,', UNDEF(0x0), INT(10), UNDEF(0x0), 'though. And that some folks have spent the better', UNDEF(0x0), INT(10), UNDEF(0x0), 'part of the year dealing with what he left behind.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32715), UNDEF(0x0), 'Unfortunately, yes...', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32716), UNDEF(0x0), 'Seeing as I was never directly involved in the', UNDEF(0x0), INT(10), UNDEF(0x0), "situation, I'll refrain from speaking on it.", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9529995918273926), UNDEF(0x0), FLOAT(1.0799999237060547), UNDEF(0x0), FLOAT(-0.7699999809265137), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0839996337890625), UNDEF(0x0), FLOAT(-172.8599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.620999813079834), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32717), UNDEF(0x0), 'Well, anyway, what really matters is that everything', UNDEF(0x0), INT(10), UNDEF(0x0), 'turned out all right in the end—and that Lapis is', UNDEF(0x0), INT(10), UNDEF(0x0), 'finally back to normal.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32718), UNDEF(0x0), 'Oh, that reminds me, actually. You mentioned', UNDEF(0x0), INT(10), UNDEF(0x0), 'yesterday you got a new body or something?', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3459997177124023), UNDEF(0x0), FLOAT(0.937999963760376), UNDEF(0x0), FLOAT(-0.1119999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.521999359130859), UNDEF(0x0), FLOAT(172.01898193359375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8889999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32719), UNDEF(0x0), 'Mhm. I was considering going back to my old one at', UNDEF(0x0), INT(10), UNDEF(0x0), 'first, but...', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-30.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_0#B[5]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32720), UNDEF(0x0), '...well, after transferring over to Marduk, Joerg', UNDEF(0x0), INT(10), UNDEF(0x0), 'recommended I switch to a new body with all', UNDEF(0x0), INT(10), UNDEF(0x0), 'the latest tech!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6059999465942383), UNDEF(0x0), FLOAT(1.1429996490478516), UNDEF(0x0), FLOAT(-0.08699998259544373), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.633998870849609), UNDEF(0x0), FLOAT(129.3189697265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4179999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.040999993681907654), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32721), UNDEF(0x0), 'Apparently, the meister has connections with a few of', UNDEF(0x0), INT(10), UNDEF(0x0), "Marduk's financial backers.", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32722), UNDEF(0x0), "Either way, as I've heard it told, this new body of hers", UNDEF(0x0), INT(10), UNDEF(0x0), 'was built to simulate her previous one—albeit with a', UNDEF(0x0), INT(10), UNDEF(0x0), "slightly 'matured' appearance.", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_4#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32723), UNDEF(0x0), 'Uh-huh! Which is why I feel right at home in this', UNDEF(0x0), INT(10), UNDEF(0x0), "thing. But the best part of all is that it'll be able to get", UNDEF(0x0), INT(10), UNDEF(0x0), 'updates in the future!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[5]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32724), UNDEF(0x0), "I can't really do much with it until it's been properly", UNDEF(0x0), INT(10), UNDEF(0x0), "optimized, of course... But I'll be able to eat my body", UNDEF(0x0), INT(10), UNDEF(0x0), 'weight in food in the meantime!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0689992904663086), UNDEF(0x0), FLOAT(1.0199999809265137), UNDEF(0x0), FLOAT(-0.11599999666213989), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.2779998779296875), UNDEF(0x0), FLOAT(-162.0279541015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8169999122619629), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_8#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookakiSit', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32725), UNDEF(0x0), 'Think you said something about your palate sensors', UNDEF(0x0), INT(10), UNDEF(0x0), 'being more accurate now, too, right? Bet things must', UNDEF(0x0), INT(10), UNDEF(0x0), 'taste like a real dream.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[9]#M[0]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32726), UNDEF(0x0), '(Sure reminds me of someone else I know...)', UNDEF(0x0), INT(10), UNDEF(0x0), "Aren't you worried about what all that eating's", UNDEF(0x0), INT(10), UNDEF(0x0), "gonna do to your friend's wallet, though?", UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[G]#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[111110[autoE0]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32727), UNDEF(0x0), "Well, I'm open to financial contributions, if you're so", UNDEF(0x0), INT(10), UNDEF(0x0), 'concerned.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1579999923706055), UNDEF(0x0), FLOAT(1.0399999618530273), UNDEF(0x0), FLOAT(-0.13799995183944702), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.040999993681907654), UNDEF(0x0), FLOAT(-0.1369999647140503), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_E#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32728), UNDEF(0x0), "Oh, wow! It almost looks like there's a bunch of", UNDEF(0x0), INT(10), UNDEF(0x0), 'smoke out there.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(100), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_E#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32729), UNDEF(0x0), 'And is it just me, or is everything swaying?', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = ['storm_02B_00_01', UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7769999504089355), UNDEF(0x0), FLOAT(1.185999870300293), UNDEF(0x0), FLOAT(0.31599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.14399999380111694), UNDEF(0x0), FLOAT(-2.9790000915527344), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9029998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = ['storm_02B_00_01', UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32730), UNDEF(0x0), "Oh, yeah. That right there's a sandstorm. Heard this", UNDEF(0x0), INT(10), UNDEF(0x0), "region gets a whole bunch of 'em at the start", UNDEF(0x0), INT(10), UNDEF(0x0), 'of spring.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32731), UNDEF(0x0), "And all that 'swaying' you see? That's called a heat", UNDEF(0x0), INT(10), UNDEF(0x0), "haze. They're a pretty common sight in", UNDEF(0x0), INT(10), UNDEF(0x0), "deserts—'specially during the summer.", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5999999046325684), UNDEF(0x0), FLOAT(1.1059999465942383), UNDEF(0x0), FLOAT(-0.11399999260902405), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.9479999542236328), UNDEF(0x0), FLOAT(-96.95797729492188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6539998054504395), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32732), UNDEF(0x0), 'According to local weather reports, sandstorms have', UNDEF(0x0), INT(10), UNDEF(0x0), 'been occurring more frequently than usual this year.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32733), UNDEF(0x0), "Fortunately, however, they've been confined to areas", UNDEF(0x0), INT(10), UNDEF(0x0), 'outside of the city, and—oh.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.309999465942383), UNDEF(0x0), FLOAT(1.056999683380127), UNDEF(0x0), FLOAT(0.49000000953674316), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.22899997234344482), UNDEF(0x0), FLOAT(-36.20399475097656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3550000190734863), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = ['t2010', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.744999885559082), UNDEF(0x0), FLOAT(1.056999683380127), UNDEF(0x0), FLOAT(0.869999885559082), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.821000099182129), UNDEF(0x0), FLOAT(-16.707000732421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.935999870300293), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = ['storm_02B_00_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteSit', UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32734), UNDEF(0x0), 'Ah! There it is!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32735), UNDEF(0x0), "Oho. So that's the famous six-star hotel, eh?", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32736), UNDEF(0x0), "Indeed it is. Situated within the city's Entertainment", UNDEF(0x0), INT(10), UNDEF(0x0), 'District, as opposed to its Cultural District.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32737), UNDEF(0x0), "It seems we've finally arrived at our destination—", UNDEF(0x0), INT(10), UNDEF(0x0), 'Tharbad.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.365999221801758), UNDEF(0x0), FLOAT(0.996999979019165), UNDEF(0x0), FLOAT(-0.12099999189376831), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0799999237060547), UNDEF(0x0), FLOAT(163.4129638671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5859999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvInoriSit', UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.040999993681907654), UNDEF(0x0), FLOAT(-0.1369999647140503), UNDEF(0x0), FLOAT(-0.13199996948242188), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_E#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32738), UNDEF(0x0), "I can't wait to see what their food is like! I've heard", UNDEF(0x0), INT(10), UNDEF(0x0), "it's simply delectable!", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7369999885559082), UNDEF(0x0), FLOAT(1.116999626159668), UNDEF(0x0), FLOAT(-0.35799992084503174), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.0859994888305664), UNDEF(0x0), FLOAT(-152.781005859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7639999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianSit', UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32739), UNDEF(0x0), '...So, those kids you mentioned should be there', UNDEF(0x0), INT(10), UNDEF(0x0), 'already, right?', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(32740), UNDEF(0x0), 'Correct. And whether or not you find them suitable', UNDEF(0x0), INT(10), UNDEF(0x0), 'for the job, I leave to your discretion.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0369997024536133), UNDEF(0x0), FLOAT(1.061999797821045), UNDEF(0x0), FLOAT(-0.2149999737739563), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.743000030517578), UNDEF(0x0), FLOAT(0.3179999589920044), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3169994354248047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.258999824523926), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.878997802734375), UNDEF(0x0), FLOAT(0.3109999895095825), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.25898742675781), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.799999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_02B_00_01

    CallFunction("EVENT_BEGIN", [INT(401)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.315999984741211), FLOAT(5.685998916625977), FLOAT(2.234999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(11.08199691772461), FLOAT(1.246999740600586), FLOAT(-6.281000137329102), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_2b01'])
    CallFunction("PTRT_LOAD", [INT(1), 'svis3_2b03'])
    CallFunction("PTRT_LOAD", [INT(2), 'svis3_2b03_01'])
    CallFunction("PTRT_LOAD", [INT(3), 'svis3_2b03_02'])
    CallFunction("PTRT_LOAD", [INT(4), 'svis3_2b04'])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3chapter02b__00', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vcar035', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("MoveCar_L3000_02B_00_01", [])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [INT(40551), 'Ride_Point1', INT(24), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [INT(40551), 'Ride_Point2', INT(173), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [INT(40551), 'Ride_Point4', INT(23), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(0.0), FLOAT(0.0), FLOAT(0.009999997913837433), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(0.2999999523162842), FLOAT(-0.2999999523162842), INT(0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(1.9829998016357422), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(40551), 'walk', INT(0), INT(1), INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEv55010', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniSitWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEv55210', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_flag", [INT(24), INT(16)])
    CallFunction("chr_set_flag", [INT(173), INT(16)])
    CallFunction("chr_set_flag", [INT(23), INT(16)])
    CallFunction("chr_set_flag", [INT(24), INT(2)])
    CallFunction("chr_set_flag", [INT(173), INT(2)])
    CallFunction("chr_set_flag", [INT(23), INT(2)])
    CallFunction("map_set_particle_fog_enable", ['storm_02B_00_01', INT(1)])
    CallFunction("map_set_particle_fog_alpha", ['storm_02B_00_01', FLOAT(0.0), INT(0), INT(3)])
    CallFunction("chr_set_pointlight_param", [INT(40551), FLOAT(0.0), FLOAT(1.299999713897705), FLOAT(0.7999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(1.0), FLOAT(8.0), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("chr_set_color", [INT(24), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(173), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(23), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("MAPOBJ_DISABLE", ['t2010'])
    CallFunction("mes_effect_coordinate", [INT(1100), INT(600), FLOAT(2.0)])
    Command("Cmd_text_0D", [INT(500), '9 de Julho de 1209, 14:10'])
    CallFunction("mes_effect_close_wait", [])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-6.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(1.8020000457763672), FLOAT(0.13799995183944702), FLOAT(-0.43999993801116943), INT(8), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(173), '#E[M]#M_G#B[3]'])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("ui_map_name_visual", [INT(0), 'pvis_l3000', INT(840), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.8959999084472656), FLOAT(0.5039999485015869), FLOAT(1.2939996719360352), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.9039993286132812), FLOAT(-134.9949951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.548999786376953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.5959997177124023), FLOAT(0.5109999179840088), FLOAT(-0.2619999647140503), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.737998962402344), FLOAT(-110.46798706054688), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.218999862670898), INT(4), INT(3), INT(-1)])
    CallFunction("chr_play_animeclip", [INT(40551), 'walk2', INT(0), INT(1), INT(0)])
    CallFunction("chr_reset_flag", [INT(24), INT(2)])
    CallFunction("chr_reset_flag", [INT(173), INT(2)])
    CallFunction("chr_reset_flag", [INT(23), INT(2)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-6.0), INT(1)])
    CallFunction("camera_lookat", [FLOAT(2.168999671936035), FLOAT(0.9199998378753662), FLOAT(-0.21399998664855957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.1279993057250977), FLOAT(1.0), FLOAT(-0.20299994945526123), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.538999557495117), FLOAT(-122.80899047851562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8190000057220459), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pointlight_enable", [INT(40551), INT(1), ''])
    Command("Cmd_text_06", [INT(173), '<#E[M]#M_2#B[3]>', INT(11), INT(32701), 'Hmph. Inacreditável!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E[3]#M_2#B_0>', INT(11), INT(32702), 'Finalmente tenho a chance de visitar Liberl e Elsaim, e eu', INT(10), 'não posso nem provar nenhuma comida?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_dynamic_bone_influence", [INT(173), FLOAT(0.5), FLOAT(0.0), '', INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(24), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_2#B_0>', INT(11), INT(32703), 'Vocês podiam pelo menos ter deixado eu comprar umas lembrancinhas!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(24), INT(173), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(24), FLOAT(10.0), FLOAT(-60.0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B[4]>', INT(11), INT(32704), 'Bem, infelizmente, estávamos com pouco tempo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(24), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', INT(11), INT(32705), 'Agora, se estivéssemos viajando por Crossbell ou', INT(10), 'Langport, teria sido uma história diferente.', INT(10), 'Mas, fazer o quê.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(1.9869999885559082), FLOAT(1.0399999618530273), FLOAT(-0.5690000057220459), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.21199995279312134), FLOAT(-165.98895263671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7519998550415039), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(23), INT(173), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', INT(11), INT(32706), 'Pessoalmente, fico feliz da gente estar correndo. Melhor ficar longe', INT(10), 'de problemas, sabe?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(23), INT(24), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_4#B_0>', INT(11), INT(32707), 'Mas não posso dizer que imaginei a gente entrando na cidade', INT(10), 'desse jeito...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(1.6389999389648438), FLOAT(1.1599998474121094), FLOAT(-0.3789999485015869), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.644998550415039), FLOAT(-167.40399169921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7519998550415039), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B[3]>', INT(11), INT(32708), 'Viagem de carro é o melhor método de transporte', INT(10), 'na República. Especialmente se quisermos permanecer', INT(10), 'indetectados.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_2#M_0#B_0>', INT(11), INT(32709), 'Uma verdade que o Dingo me ensinou, aliás.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(23), INT(24), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_0#B_0>', INT(11), INT(32710), 'É mesmo...?'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), FLOAT(0.5)])
    CallFunction("PTRT_SHOW", [INT(0), INT(1), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(2.165999412536621), FLOAT(1.0), FLOAT(-0.5449998378753662), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.3559999465942383), FLOAT(168.37799072265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9729998111724854), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-0.11599999666213989), FLOAT(0.0), FLOAT(0.09999999403953552), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), FLOAT(0.5)])
    CallFunction("PTRT_ERASE", [INT(0), INT(1)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(173), FLOAT(0.09999999403953552), FLOAT(0.0), '', INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(23), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_0#B_0>', INT(11), INT(32711), 'Oh? Você conhecia ele também?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(23), INT(173), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', INT(11), INT(32712), 'Conhecia. Costumava fazer uns trabalhos por baixo dos panos', INT(10), 'com ele, na verdade. Foi ele quem me apresentou', INT(10), 'ao Arkride.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', INT(11), INT(32713), 'A gente se dava muito bem, eu diria—por conta da gente', INT(10), 'ter a mesma idade e tal. Poxa, a gente até bebeu', INT(10), 'umas juntos.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(23), FLOAT(0.0), FLOAT(-10.0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_2#B[3]>', INT(11), INT(32714), 'Mas ouvi o que aconteceu com ele em novembro passado.', INT(10), 'E que um pessoal passou a maior parte do ano', INT(10), 'lidando com o que ele deixou para trás.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E[9]#M_2#B_0>', INT(11), INT(32715), 'Infelizmente, sim...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', INT(11), INT(32716), 'Como eu nunca estive diretamente envolvido na', INT(10), 'situação, vou me abster de falar sobre isso.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(1.9529995918273926), FLOAT(1.0799999237060547), FLOAT(-0.7699999809265137), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.0839996337890625), FLOAT(-172.8599853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.620999813079834), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(173), FLOAT(0.19999998807907104), FLOAT(0.0), '', INT(0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(0.0), FLOAT(0.0), FLOAT(0.09999999403953552), FLOAT(0.0)])
    CallFunction("chr_face", [INT(173), '#E_0#M_0#B_0'])
    CallFunction("PTRT_SHOW", [INT(2), FLOAT(0.5), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("PTRT_ERASE", [INT(1), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("PTRT_SHOW", [INT(3), FLOAT(0.5), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("PTRT_ERASE", [INT(2), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(3), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(23), FLOAT(0.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', INT(11), INT(32717), 'Bom, de qualquer forma, o que importa mesmo é que tudo', INT(10), 'acabou bem no final—e que a Lapis está', INT(10), 'finalmente normal de novo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(23), INT(173), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', INT(11), INT(32718), 'Ah, isso me lembra, na verdade. Você mencionou', INT(10), 'ontem que conseguiu um corpo novo ou algo assim?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.3459997177124023), FLOAT(0.937999963760376), FLOAT(-0.1119999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.521999359130859), FLOAT(172.01898193359375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8889999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_HEAD_YES", [INT(173), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(173), '<#E[1]#M_0#B_0>', INT(11), INT(32719), 'Uhum. Eu tava pensando em voltar pro meu antigo', INT(10), 'no começo, mas...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(173), FLOAT(-30.0), FLOAT(0.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_0#B[5]>', INT(11), INT(32720), '...bem, depois de transferir para a Marduk, o Joerg', INT(10), 'recomendou que eu mudasse para um corpo novo com toda', INT(10), 'a tecnologia de ponta!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(1.6059999465942383), FLOAT(1.1429996490478516), FLOAT(-0.08699998259544373), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.633998870849609), FLOAT(129.3189697265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.4179999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-0.040999993681907654), FLOAT(0.0), FLOAT(0.09999999403953552), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', INT(11), INT(32721), 'Aparentemente, o mestre tem conexões com alguns dos', INT(10), 'apoiadores financeiros da Marduk.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(24), INT(173), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(24), FLOAT(10.0), FLOAT(-60.0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', INT(11), INT(32722), 'De qualquer forma, pelo que ouvi dizer, esse corpo novo dela', INT(10), 'foi construído para simular o anterior—embora com uma', INT(10), "aparência levemente mais 'madura'."])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(173), INT(24), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(173), FLOAT(0.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(173), '<#E_4#M_0#B_0>', INT(11), INT(32723), 'Aham! É por isso que me sinto em casa nessa', INT(10), 'coisa. Mas a melhor parte de tudo é que ele vai poder receber', INT(10), 'atualizações no futuro!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E[5]#M_4#B_0>', INT(11), INT(32724), 'Eu não posso fazer muita coisa com ele até ser devidamente', INT(10), 'otimizado, claro... Mas vou poder comer meu peso', INT(10), 'em comida enquanto isso!'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(4), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(2.0689992904663086), FLOAT(1.0199999809265137), FLOAT(-0.11599999666213989), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.2779998779296875), FLOAT(-162.0279541015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8169999122619629), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(24), FLOAT(0.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(23), '#E_8#M_4#B_0'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(4), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WAIT", [INT(23)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvHookakiSit', INT(-1), INT(1)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_4#B_0>', INT(11), INT(32725), 'Acho que você falou algo sobre seus sensores de paladar', INT(10), 'estarem mais precisos agora também, né? Aposto que as coisas devem', INT(10), 'ter um gosto de sonho.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[9]#M[0]#B_0>', INT(11), INT(32726), '(Isso com certeza me lembra outra pessoa que conheço...)', INT(10), 'Mas você não se preocupa com o que toda essa comilança', INT(10), 'vai fazer com a carteira do seu amigo?'])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("chr_face", [INT(23), '#E[G]#M_4#B_0'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E[111110[autoE0]]#M_0#B_0>', INT(11), INT(32727), 'Bem, estou aberta a contribuições financeiras, se você está tão', INT(10), 'preocupado.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    CallFunction("camera_lookat", [FLOAT(2.1579999923706055), FLOAT(1.0399999618530273), FLOAT(-0.13799995183944702), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(173), FLOAT(0.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(173), FLOAT(0.09999999403953552), FLOAT(0.0), '', INT(0)])
    CallFunction("chr_set_flag", [INT(173), or1(INT(4), INT(8))])
    Command("SetAnimation", [INT(173), INT(2), 'AniSitWait', FLOAT(1.0), FLOAT(1.0), INT(0)])
    CallFunction("chr_move_to", [INT(173), FLOAT(-0.040999993681907654), FLOAT(-0.1369999647140503), FLOAT(0.09999999403953552), multiply(FLOAT(1.0), FLOAT(0.20999997854232788)), INT(0), INT(64)])
    Command("Cmd_text_06", [INT(173), '<#E_E#M_0#B_0>', INT(11), INT(32728), 'Nossa, uau! Quase parece que tem um monte de', INT(10), 'fumaça lá fora.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E_0#M_0#B_0'])
    CallFunction("chr_look_dir", [INT(23), FLOAT(0.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.5)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(500), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(500), INT(0), INT(5), INT(100), INT(0), INT(90), INT(0), INT(2), INT(2), INT(2)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(173), '<#E_E#M_0#B_0>', INT(11), INT(32729), 'E é só eu, ou está tudo balançando?'])
    CallFunction("wait_prompt", [])
    CallFunction("map_set_particle_fog_alpha", ['storm_02B_00_01', FLOAT(1.0), INT(2), INT(3)])
    CallFunction("camera_lookat", [FLOAT(1.7769999504089355), FLOAT(1.185999870300293), FLOAT(0.31599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.14399999380111694), FLOAT(-2.9790000915527344), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9029998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("map_set_particle_fog_alpha", ['storm_02B_00_01', INT(1), INT(2), INT(3)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', INT(11), INT(32730), 'Ah, sim. Aquilo ali é uma tempestade de areia. Ouvi dizer que essa', INT(10), 'região tem um monte delas no começo', INT(10), 'da primavera.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', INT(11), INT(32731), "E todo esse 'balanço' que você vê? Isso se chama miragem", INT(10), 'de calor. São bem comuns em', INT(10), 'desertos—especialmente durante o verão.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(1.5999999046325684), FLOAT(1.1059999465942383), FLOAT(-0.11399999260902405), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.9479999542236328), FLOAT(-96.95797729492188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6539998054504395), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', INT(11), INT(32732), 'De acordo com a previsão do tempo local, tempestades de areia têm', INT(10), 'ocorrido com mais frequência que o normal este ano.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', INT(11), INT(32733), 'Felizmente, no entanto, elas têm se confinado a áreas', INT(10), 'fora da cidade, e—oh.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-6.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(2.309999465942383), FLOAT(1.056999683380127), FLOAT(0.49000000953674316), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.22899997234344482), FLOAT(-36.20399475097656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3550000190734863), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("MAPOBJ_ENABLE", ['t2010'])
    CallFunction("camera_lookat", [FLOAT(2.744999885559082), FLOAT(1.056999683380127), FLOAT(0.869999885559082), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.821000099182129), FLOAT(-16.707000732421875), FLOAT(-0.0), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.935999870300293), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), FLOAT(2.5), INT(0)])
    CallFunction("map_set_particle_fog_alpha", ['storm_02B_00_01', FLOAT(0.0), FLOAT(2.5), INT(3)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvGyuRyoteSit', FLOAT(-1.0), FLOAT(1.0), INT(0)])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_0#B_0>', INT(11), INT(32734), 'Ah! Ali está!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', INT(11), INT(32735), 'Oho. Então esse é o famoso hotel seis estrelas, hein?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', INT(11), INT(32736), 'É sim. Situado dentro do Distrito de Entretenimento', INT(10), 'da cidade, ao contrário do Distrito Cultural.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', INT(11), INT(32737), 'Parece que finalmente chegamos ao nosso destino—', INT(10), 'Tharbad.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-6.0), INT(1)])
    CallFunction("camera_lookat", [FLOAT(2.365999221801758), FLOAT(0.996999979019165), FLOAT(-0.12099999189376831), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.0799999237060547), FLOAT(163.4129638671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.5859999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvInoriSit', FLOAT(1.0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-0.040999993681907654), FLOAT(-0.1369999647140503), FLOAT(-0.13199996948242188), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(173), '<#E_E#M_4#B_0>', INT(11), INT(32738), 'Mal posso esperar pra ver como é a comida deles! Ouvi dizer', INT(10), 'que é simplesmente deliciosa!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(1.7369999885559082), FLOAT(1.116999626159668), FLOAT(-0.35799992084503174), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.0859994888305664), FLOAT(-152.781005859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7639999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvSianSit', FLOAT(-1.0), FLOAT(1.0), INT(0)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_2#B_0>', INT(11), INT(32739), '...Então, aquelas crianças que você mencionou já devem estar lá,', INT(10), 'certo?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(24), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', INT(11), INT(32740), 'Correto. E se você as achará adequadas ou não', INT(10), 'para o trabalho, deixo a seu critério.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-6.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(2.0369997024536133), FLOAT(1.061999797821045), FLOAT(-0.2149999737739563), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.743000030517578), FLOAT(0.3179999589920044), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3169994354248047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.258999824523926), FLOAT(2.0), INT(3), INT(-1)])
    CallFunction("chr_set_pointlight_enable", [INT(40551), INT(0), ''])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("sound_play_se", [INT(40503), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.878997802734375), FLOAT(0.3109999895095825), FLOAT(-0.0), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(63.25898742675781), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(1.799999713897705)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("sound_stop_se", [INT(40503), INT(1)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13104
    set_current_function("EV_02B_00_01_END")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_02B_00_01_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13128
    set_current_function("QSK301_04_00")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(7524), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.07999998331069946), UNDEF(0x0), FLOAT(1.1599998474121094), UNDEF(0x0), FLOAT(-4.410999298095703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'battle/atk_chr0009_20', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar060', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), 'mon0019', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), '', UNDEF(0x0), 'mon0106', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), '', UNDEF(0x0), 'mon0107', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), '', UNDEF(0x0), 'mon0108', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'e47evt04', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0)],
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
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0), FLOAT(-13.670997619628906), UNDEF(0x0), FLOAT(0.05499999225139618), UNDEF(0x0), FLOAT(-15.667999267578125), UNDEF(0x0), FLOAT(201.2259521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(13.670997619628906), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.667999267578125), UNDEF(0x0), FLOAT(21.225997924804688), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), FLOAT(7.362998962402344), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), INT(11131), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), 'Center_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0), FLOAT(11.334999084472656), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), FLOAT(-16.96399688720703), UNDEF(0x0), FLOAT(120.71298217773438), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(14.196998596191406), UNDEF(0x0), FLOAT(0.06099998950958252), UNDEF(0x0), FLOAT(-12.229999542236328), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(15.115997314453125), UNDEF(0x0), FLOAT(0.08199998736381531), UNDEF(0x0), FLOAT(-13.770999908447266), UNDEF(0x0), FLOAT(346.304931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(16.0), UNDEF(0x0), FLOAT(0.09700000286102295), UNDEF(0x0), FLOAT(-13.16299819946289), UNDEF(0x0), FLOAT(336.9208984375), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(13.199996948242188), UNDEF(0x0), FLOAT(0.04399999976158142), UNDEF(0x0), FLOAT(-13.9739990234375), UNDEF(0x0), FLOAT(8.190998077392578), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(12.552997589111328), UNDEF(0x0), FLOAT(0.023999996483325958), UNDEF(0x0), FLOAT(-13.379997253417969), UNDEF(0x0), FLOAT(12.376998901367188), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(13.131999969482422), UNDEF(0x0), FLOAT(0.026000000536441803), UNDEF(0x0), FLOAT(-8.199996948242188), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(16.31299591064453), UNDEF(0x0), FLOAT(0.0729999840259552), UNDEF(0x0), FLOAT(-7.022998809814453), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(11.57699966430664), UNDEF(0x0), FLOAT(-0.0019999993965029716), UNDEF(0x0), FLOAT(-5.270999908447266), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(15.638999938964844), UNDEF(0x0), FLOAT(0.04899999499320984), UNDEF(0x0), FLOAT(-4.340000152587891), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), '#E_6#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Some time later—', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.069999694824219), UNDEF(0x0), FLOAT(1.440999984741211), UNDEF(0x0), FLOAT(-0.8489999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.8079986572265625), UNDEF(0x0), FLOAT(1.1589999198913574), UNDEF(0x0), FLOAT(-2.620999336242676), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.560998916625977), UNDEF(0x0), FLOAT(0.9769999980926514), UNDEF(0x0), FLOAT(-0.9900000095367432), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(2427), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.298999786376953), UNDEF(0x0), FLOAT(1.1299996376037598), UNDEF(0x0), FLOAT(-0.20099997520446777), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0929999351501465), UNDEF(0x0), FLOAT(26.587997436523438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9240000247955322), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_6#M_4#B[3]>', UNDEF(0x0), "Hah! Looks like I managed to shake 'em!", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_6#M_4#B_0>', UNDEF(0x0), "Buyin' that black market Zecht Arms tech really did", UNDEF(0x0), INT(10), UNDEF(0x0), 'pay off in spades!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#L[7]#G[3]#M_0#B_0>', UNDEF(0x0), "No one can catch up to me now—not even Beauty's", UNDEF(0x0), INT(10), UNDEF(0x0), 'Blade!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.402000427246094), UNDEF(0x0), FLOAT(1.8829998970031738), UNDEF(0x0), FLOAT(5.123998641967773), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.427999496459961), UNDEF(0x0), FLOAT(0.6729998588562012), UNDEF(0x0), FLOAT(4.938999176025391), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.181999206542969), UNDEF(0x0), FLOAT(1.001999855041504), UNDEF(0x0), FLOAT(6.625), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), FLOAT(8.793998718261719), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(10.931999206542969), UNDEF(0x0), FLOAT(141.8179931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), FLOAT(11.382999420166016), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.6399993896484375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.125999450683594), UNDEF(0x0), FLOAT(1.1299996376037598), UNDEF(0x0), FLOAT(7.440999984741211), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.552997589111328), UNDEF(0x0), FLOAT(121.66400146484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.484999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_0#M_4#B_0>', UNDEF(0x0), "<KR>Heheh. They'll never guess my stock's THIS far outta", UNDEF(0x0), INT(10), UNDEF(0x0), 'the city!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<KR>Burned the midnight oil to create those molds, so you', UNDEF(0x0), INT(10), UNDEF(0x0), "better believe I'm gonna use them! Maybe I'll head to", UNDEF(0x0), INT(10), UNDEF(0x0), "Elsaim's Entertainment District nex—", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Afraid this is as far as you go, lady.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.629997253417969), UNDEF(0x0), FLOAT(0.0599999874830246), UNDEF(0x0), FLOAT(-14.090999603271484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.733997344970703), UNDEF(0x0), FLOAT(1.8399996757507324), UNDEF(0x0), FLOAT(-7.719999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.395000457763672), UNDEF(0x0), FLOAT(0.748999834060669), UNDEF(0x0), FLOAT(-13.880996704101562), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), FLOAT(14.229000091552734), UNDEF(0x0), FLOAT(0.06599998474121094), UNDEF(0x0), FLOAT(-5.597999572753906), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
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
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_E#M_6#B_0>', UNDEF(0x0), '<KR>What?!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.420997619628906), UNDEF(0x0), FLOAT(0.7699999809265137), UNDEF(0x0), FLOAT(-8.427997589111328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.698999404907227), UNDEF(0x0), FLOAT(20.95800018310547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.741998672485352), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuanLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(4419), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), '<K>We found you...!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_A#M_0#B_0>', UNDEF(0x0), '<K>Thanks for leading us to your stash, granny.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "<KR>H-How'd you find me?!", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "<KR>There's no way you could've seen me leave the city!", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "<K>That's where our boss' cunning comes in.", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.243999481201172), UNDEF(0x0), FLOAT(1.610999584197998), UNDEF(0x0), FLOAT(-13.865997314453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.0839996337890625), UNDEF(0x0), FLOAT(156.053955078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.309999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'You see, when you passed me by earlier, I managed to', UNDEF(0x0), INT(10), UNDEF(0x0), 'slip a single counterfeit token into your clothes.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.039997100830078), UNDEF(0x0), FLOAT(1.2669997215270996), UNDEF(0x0), FLOAT(-5.418998718261719), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.359996795654297), UNDEF(0x0), FLOAT(22.95800018310547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(13.701000213623047), UNDEF(0x0), FLOAT(0.06599998474121094), UNDEF(0x0), FLOAT(-5.105998992919922), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(41114), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.632999420166016), UNDEF(0x0), FLOAT(0.2569999694824219), UNDEF(0x0), FLOAT(-5.295999526977539), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(44.735992431640625), UNDEF(0x0), FLOAT(19.097999572753906), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8220000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6449999809265137), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<K>Wha...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<KR>When we received it from the casino, I registered its', UNDEF(0x0), INT(10), UNDEF(0x0), 'data with my Xipha—just in case, you understand.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>With that info at hand, it was only a matter of', UNDEF(0x0), INT(10), UNDEF(0x0), 'utilizing shard search and a map application to guide', UNDEF(0x0), INT(10), UNDEF(0x0), 'us straight to you. And, it seems, your entire supply.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>Split-second decision making... Hah. Knew teaming', UNDEF(0x0), INT(10), UNDEF(0x0), 'up was the right call.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.5), UNDEF(0x0), FLOAT(1.2899999618530273), UNDEF(0x0), FLOAT(-11.2969970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7919998168945312), UNDEF(0x0), FLOAT(173.720947265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.193998336791992), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>...So, Magisa, was it? You're not goin' anywhere—not", UNDEF(0x0), INT(10), UNDEF(0x0), 'even with that gimmick of yours.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_6#M[F]#B_0>', UNDEF(0x0), '<KR>Nngh...!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.045997619628906), UNDEF(0x0), FLOAT(1.2749996185302734), UNDEF(0x0), FLOAT(-5.395999908447266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.093997955322266), UNDEF(0x0), FLOAT(87.583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7189998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<W500><S2>...to...ell...', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), '<K>Huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_A#M_2#B_0>', UNDEF(0x0), '<K>...Oh, no.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.09499740600586), UNDEF(0x0), FLOAT(1.376999855041504), UNDEF(0x0), FLOAT(-5.438999176025391), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1579999923706055), UNDEF(0x0), FLOAT(7.821998596191406), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0949997901916504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8949999809265137), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Teburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), '<S5>GO TO HELL!!!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E[7]#M_6#B_0>', UNDEF(0x0), '<S5>This always happens! First it was the Special', UNDEF(0x0), INT(10), UNDEF(0x0), 'Support Section, then those stupid', UNDEF(0x0), INT(10), UNDEF(0x0), 'inspectors from the Empire...!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), "<S5>I mean, don't you feel the least bit of shame", UNDEF(0x0), INT(10), UNDEF(0x0), 'for scheming against a frail old woman', UNDEF(0x0), INT(10), UNDEF(0x0), 'like me?! Well?!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<KR>M-My ears are ringing...', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), "<K>Whoa! Guess even Rosenberg tech isn't immune to", UNDEF(0x0), INT(10), UNDEF(0x0), 'her voice...', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.717998504638672), UNDEF(0x0), FLOAT(1.376999855041504), UNDEF(0x0), FLOAT(-11.590999603271484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.644998550415039), UNDEF(0x0), FLOAT(-2.6939992904663086), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9579992294311523), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<K>What a stupid question. Who do you think you're", UNDEF(0x0), INT(10), UNDEF(0x0), 'dealing with here, lady?', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), '<K>We may not look it, but all of us are former', UNDEF(0x0), INT(10), UNDEF(0x0), 'inhabitants of the underside of society—', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.145000457763672), UNDEF(0x0), FLOAT(1.376999855041504), UNDEF(0x0), FLOAT(-5.33799934387207), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5709996223449707), UNDEF(0x0), FLOAT(44.08000183105469), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8689999580383301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), "<S5>You think I give a rat's ass who you are?!", UNDEF(0x0), INT(10), UNDEF(0x0), "I'm a black market trader, for Goddess' sake!", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), "I've spent half a century experiencing the sweet", UNDEF(0x0), INT(10), UNDEF(0x0), 'flavors of triumph, the bitter tastes of loss...', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_6#M_4#B_0>', UNDEF(0x0), "<S6>And I'm never giving this life up!", UNDEF(0x0), INT(10), UNDEF(0x0), "So don't you ever mess with the", UNDEF(0x0), INT(10), UNDEF(0x0), 'con-artist crone again, you hear?!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.20199966430664), UNDEF(0x0), FLOAT(-0.7139999866485596), UNDEF(0x0), FLOAT(-1.2929997444152832), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.148998260498047), UNDEF(0x0), FLOAT(2.3559999465942383), UNDEF(0x0), FLOAT(-7.288999557495117), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(38.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.148998260498047), UNDEF(0x0), FLOAT(0.995999813079834), UNDEF(0x0), FLOAT(-1.2899999618530273), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(41445), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(14.090999603271484), UNDEF(0x0), FLOAT(0.08199998736381531), UNDEF(0x0), FLOAT(-13.545997619628906), UNDEF(0x0), FLOAT(346.304931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(14.974998474121094), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(-12.937999725341797), UNDEF(0x0), FLOAT(336.9208984375), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(13.1719970703125), UNDEF(0x0), FLOAT(0.06299999356269836), UNDEF(0x0), FLOAT(-12.004997253417969), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(12.174999237060547), UNDEF(0x0), FLOAT(0.04399999976158142), UNDEF(0x0), FLOAT(-13.74899673461914), UNDEF(0x0), FLOAT(8.190998077392578), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(11.527999877929688), UNDEF(0x0), FLOAT(0.03099999576807022), UNDEF(0x0), FLOAT(-13.154998779296875), UNDEF(0x0), FLOAT(12.376998901367188), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), FLOAT(14.227996826171875), UNDEF(0x0), FLOAT(0.06599998474121094), UNDEF(0x0), FLOAT(-0.7969999313354492), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(13.131999969482422), UNDEF(0x0), FLOAT(0.026000000536441803), UNDEF(0x0), FLOAT(-3.3989992141723633), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(16.31299591064453), UNDEF(0x0), FLOAT(0.0729999840259552), UNDEF(0x0), FLOAT(-2.221999168395996), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(11.57699966430664), UNDEF(0x0), FLOAT(-0.0019999993965029716), UNDEF(0x0), FLOAT(-0.46999990940093994), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(15.638999938964844), UNDEF(0x0), FLOAT(0.04899999499320984), UNDEF(0x0), FLOAT(0.4609999656677246), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.035999298095703), UNDEF(0x0), FLOAT(0.9219999313354492), UNDEF(0x0), FLOAT(-9.567996978759766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.988998413085938), UNDEF(0x0), FLOAT(-5.58599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.948999404907227), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), "<KR>Oh, you've gotta be kiddin' me!", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K>I knew she was planning something!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "<KR>I hadn't realized you'd prepared for the occasion.", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_6#M_4#B_0>', UNDEF(0x0), '<K>Just a few more Zecht Arms products from the black', UNDEF(0x0), INT(10), UNDEF(0x0), "market! Now, don't screw this up, bots!", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<KR>I refuse to lose...!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>C'mon. Let's end this!", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSK301_04_00

    CallFunction("EVENT_BEGIN", [INT(7524)])
    CallFunction("sound_set_voice_volume", [INT(24), FLOAT(-60.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(0.07999998331069946), FLOAT(1.1599998474121094), FLOAT(-4.410999298095703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.0), FLOAT(0.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'battle/atk_chr0009_20', INT(1)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(11131), '', '', INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar060', '', INT(0)])
    CallFunction("chr_create", [INT(40501), '', 'mon0019', INT(0)])
    CallFunction("chr_create", [INT(40502), '', 'mon0106', INT(0)])
    CallFunction("chr_create", [INT(40503), '', 'mon0107', INT(0)])
    CallFunction("chr_create", [INT(40504), '', 'mon0108', INT(0)])
    CallFunction("chr_create", [INT(20002), '', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'e47evt04', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11131), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40501), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40502), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40503), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40504), INT(0), INT(0)])
    CallFunction("CHR_ERASE", [INT(17)])
    CallFunction("CHR_ERASE", [INT(18)])
    CallFunction("CHR_ERASE", [INT(23)])
    CallFunction("CHR_ERASE", [INT(24)])
    CallFunction("CHR_ERASE", [INT(173)])
    CallFunction("CHR_ERASE", [INT(40862)])
    CallFunction("CHR_ERASE", [INT(20002)])
    CallFunction("CHR_ERASE", [INT(40801)])
    CallFunction("CHR_ERASE", [INT(40501)])
    CallFunction("CHR_ERASE", [INT(40502)])
    CallFunction("CHR_ERASE", [INT(40503)])
    CallFunction("CHR_ERASE", [INT(40504)])
    CallFunction("chr_set_pos", [INT(20002), FLOAT(-13.670997619628906), FLOAT(0.05499999225139618), FLOAT(-15.667999267578125), FLOAT(201.2259521484375)])
    CallFunction("chr_set_pos", [INT(40862), FLOAT(13.670997619628906), FLOAT(0.0), FLOAT(5.667999267578125), FLOAT(21.225997924804688)])
    CallFunction("chr_set_pos", [INT(11131), FLOAT(7.362998962402344), FLOAT(0.0), FLOAT(0.0), FLOAT(180.0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3002), INT(501), INT(11131), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), INT(1), INT(1), INT(0), 'Center_Point', or1(INT(3), INT(256))])
    Command("SetAnimation", [INT(11131), INT(2), 'AniDash', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_pos", [INT(20002), FLOAT(11.334999084472656), FLOAT(0.0009999996982514858), FLOAT(-16.96399688720703), FLOAT(120.71298217773438)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(14.196998596191406), FLOAT(0.06099998950958252), FLOAT(-12.229999542236328), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(15.115997314453125), FLOAT(0.08199998736381531), FLOAT(-13.770999908447266), FLOAT(346.304931640625)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(16.0), FLOAT(0.09700000286102295), FLOAT(-13.16299819946289), FLOAT(336.9208984375)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(13.199996948242188), FLOAT(0.04399999976158142), FLOAT(-13.9739990234375), FLOAT(8.190998077392578)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(12.552997589111328), FLOAT(0.023999996483325958), FLOAT(-13.379997253417969), FLOAT(12.376998901367188)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(13.131999969482422), FLOAT(0.026000000536441803), FLOAT(-8.199996948242188), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40502), FLOAT(16.31299591064453), FLOAT(0.0729999840259552), FLOAT(-7.022998809814453), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40503), FLOAT(11.57699966430664), FLOAT(-0.0019999993965029716), FLOAT(-5.270999908447266), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40504), FLOAT(15.638999938964844), FLOAT(0.04899999499320984), FLOAT(-4.340000152587891), FLOAT(180.0)])
    CallFunction("map_start_loop_move", [FLOAT(30.0), FLOAT(0.5)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(11131), '#E_6#M_4#B_0'])
    Command("Cmd_text_06", [INT(65535), '<C1>Um tempo depois—'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.069999694824219), FLOAT(1.440999984741211), FLOAT(-0.8489999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(5.8079986572265625), FLOAT(1.1589999198913574), FLOAT(-2.620999336242676), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.560998916625977), FLOAT(0.9769999980926514), FLOAT(-0.9900000095367432), INT(3), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("SOUND_PLAY_BGM", [INT(2427), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("sound_set_voice_volume", [INT(24), FLOAT(6.0), INT(2)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.298999786376953), FLOAT(1.1299996376037598), FLOAT(-0.20099997520446777), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.0929999351501465), FLOAT(26.587997436523438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9240000247955322), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.09999084472656), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(11131), '<#E_6#M_4#B[3]>', 'Hah! Parece que consegui despistar eles!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11131), '<#E_6#M_4#B_0>', 'Comprar aquela tecnologia da Zecht Arms no mercado', INT(10), 'negro valeu cada centavo!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11131), '<#L[7]#G[3]#M_0#B_0>', 'Ninguém pode me alcançar agora... nem a Lâmina', INT(10), 'da Beleza!'])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.25)])
    CallFunction("map_reset_loop_move", [])
    CallFunction("effect_stop", [INT(65535), INT(501), INT(1), FLOAT(0.0)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(11.402000427246094), FLOAT(1.8829998970031738), FLOAT(5.123998641967773), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(5.427999496459961), FLOAT(0.6729998588562012), FLOAT(4.938999176025391), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(11.181999206542969), FLOAT(1.001999855041504), FLOAT(6.625), INT(3), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(40862)])
    CallFunction("chr_set_pos", [INT(11131), FLOAT(8.793998718261719), FLOAT(-0.008999999612569809), FLOAT(10.931999206542969), FLOAT(141.8179931640625)])
    CallFunction("chr_move_to", [INT(11131), FLOAT(11.382999420166016), FLOAT(-0.008999999612569809), FLOAT(7.6399993896484375), FLOAT(4.0), INT(3), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_wait_move", [INT(11131)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(11.125999450683594), FLOAT(1.1299996376037598), FLOAT(7.440999984741211), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.552997589111328), FLOAT(121.66400146484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.484999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.09999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(11131), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(11131), '<#E_0#M_4#B_0>', '<KR>Heheh. Nunca vão imaginar que meu estoque tá TÃO', INT(10), 'longe da cidade!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11131), '<#E[1]#M_0#B_0>', '<KR>Virei noites fazendo esses moldes, então pode apostar', INT(10), 'que eu vou usar! Talvez eu vá pro Distrito de', INT(10), 'Entretenimento de Elsaim agor—'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("chr_set_display_name", [INT(23), 'Voz'])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', 'Sinto dizer que é o fim da linha, senhora.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(23), ''])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.629997253417969), FLOAT(0.0599999874830246), FLOAT(-14.090999603271484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(12.733997344970703), FLOAT(1.8399996757507324), FLOAT(-7.719999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.395000457763672), FLOAT(0.748999834060669), FLOAT(-13.880996704101562), INT(3), INT(3), INT(-1)])
    Command("SetAnimation", [INT(11131), INT(2), 'AniEvKintyo2Loop'])
    CallFunction("chr_set_pos", [INT(11131), FLOAT(14.229000091552734), FLOAT(0.06599998474121094), FLOAT(-5.597999572753906), FLOAT(180.0)])
    CallFunction("CHR_SHOW", [INT(17)])
    CallFunction("CHR_SHOW", [INT(18)])
    CallFunction("CHR_SHOW", [INT(23)])
    CallFunction("CHR_SHOW", [INT(24)])
    CallFunction("CHR_SHOW", [INT(173)])
    CallFunction("CHR_SHOW", [INT(20002)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(11131), '<#E_E#M_6#B_0>', '<KR>O quê?!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.420997619628906), FLOAT(0.7699999809265137), FLOAT(-8.427997589111328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.698999404907227), FLOAT(20.95800018310547), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.741998672485352), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(11131), INT(2), 'AniEvHuanLoop'])
    CallFunction("SOUND_PLAY_BGM", [INT(4419), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_0#B_0>', '<K>Te achamos...!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_A#M_0#B_0>', '<K>Valeu por levar a gente até o seu esconderijo, vovó.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11131), '<#E_8#M_2#B_0>', '<KR>C-Como vocês me encontraram?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11131), '<#E_6#M_2#B_0>', '<KR>Não tem como vocês terem me visto sair da cidade!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_0#M_A#B_0>', '<K>É aí que entra a esperteza do nosso chefe.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(13.243999481201172), FLOAT(1.610999584197998), FLOAT(-13.865997314453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.0839996337890625), FLOAT(156.053955078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.309999942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', 'Sabe, quando passou por mim mais cedo, consegui', INT(10), 'colocar uma ficha falsa nas suas roupas.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.039997100830078), FLOAT(1.2669997215270996), FLOAT(-5.418998718261719), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.359996795654297), FLOAT(22.95800018310547), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.75), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(11131), INT(2), 'AniEvKintyo2'])
    CallFunction("CHR_SHOW", [INT(40801)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(13.701000213623047), FLOAT(0.06599998474121094), FLOAT(-5.105998992919922), FLOAT(180.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("EMO_BIKHATE", [INT(11131), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41114), FLOAT(3.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(13.632999420166016), FLOAT(0.2569999694824219), FLOAT(-5.295999526977539), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(44.735992431640625), FLOAT(19.097999572753906), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8220000267028809), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6449999809265137), INT(2), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(11131), '<#E_8#M_2#B_0>', '<K>O quê...?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', '<KR>Quando recebemos ela do cassino, registrei os dados', INT(10), 'no meu Xipha... só por precaução, entende?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', '<KR>Com essa informação, foi só usar a busca por shard', INT(10), 'e um app de mapa pra nos guiar direto até você.', INT(10), 'E, pelo visto, até todo o seu estoque.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', '<K>Decisões rápidas... Hah. Sabia que formar uma', INT(10), 'equipe era a escolha certa.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.5), FLOAT(1.2899999618530273), FLOAT(-11.2969970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.7919998168945312), FLOAT(173.720947265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.193998336791992), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', '<K>...Então, Magisa, né? Você não vai a lugar nenhum...', INT(10), 'nem com esse seu truque aí.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11131), '<#E_6#M[F]#B_0>', '<KR>Nngh...!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.045997619628906), FLOAT(1.2749996185302734), FLOAT(-5.395999908447266), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.093997955322266), FLOAT(87.583984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7189998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(11131), '<#E[9]#M_2#B_0>', '<W500><S2>...pro...erno...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E_E#M_2#B_0>', '<K>Hã?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_A#M_2#B_0>', '<K>...Ah, não.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.09499740600586), FLOAT(1.376999855041504), FLOAT(-5.438999176025391), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.1579999923706055), FLOAT(7.821998596191406), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0949997901916504), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8949999809265137), FLOAT(0.5), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_vibrate", [FLOAT(0.03999999165534973), FLOAT(0.03999999165534973), FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), FLOAT(0.019999995827674866), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    Command("SetAnimation", [INT(11131), INT(2), 'AniEvKintyo2Teburi'])
    Command("Cmd_text_06", [INT(11131), '<#E_6#M_6#B_0>', '<S5>VÃO PRO INFERNO!!!'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_vibrate", [FLOAT(0.03999999165534973), FLOAT(0.03999999165534973), FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), FLOAT(0.019999995827674866), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(11131), '<#E[7]#M_6#B_0>', '<S5>Isso sempre acontece! Primeiro foi a Seção de', INT(10), 'Apoio Especial, depois aqueles inspetores', INT(10), 'idiotas do Império...!'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_vibrate", [FLOAT(0.03999999165534973), FLOAT(0.03999999165534973), FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), FLOAT(0.019999995827674866), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(11131), '<#E_6#M_6#B_0>', '<S5>Digo, vocês não sentem nem um pingo de vergonha', INT(10), 'de tramar contra uma pobre velhinha', INT(10), 'como eu?! Hein?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E[9]#M_2#B_0>', '<KR>M-Meus ouvidos tão zumbindo...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_E#M_2#B_0>', '<K>Uou! Parece que nem a tecnologia Rosenberg é imune', INT(10), 'à voz dela...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.717998504638672), FLOAT(1.376999855041504), FLOAT(-11.590999603271484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.644998550415039), FLOAT(-2.6939992904663086), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.9579992294311523), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(17), '<#E[1]#M_0#B_0>', '<K>Que pergunta idiota. Com quem você acha que tá', INT(10), 'lidando aqui, senhora?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_0#B_0>', '<K>Podemos não parecer, mas todos nós somos ex-', INT(10), 'habitantes do submundo da sociedade—'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.145000457763672), FLOAT(1.376999855041504), FLOAT(-5.33799934387207), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.5709996223449707), FLOAT(44.08000183105469), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8689999580383301), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_vibrate", [FLOAT(0.03999999165534973), FLOAT(0.03999999165534973), FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), FLOAT(0.019999995827674866), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(11131), '<#E_6#M_6#B_0>', '<S5>Você acha que eu tô ligando pra quem vocês são?!', INT(10), 'Eu sou uma negociante do mercado negro,', INT(10), 'pelo amor da Deusa!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11131), '<#E[7]#M_2#B_0>', 'Passei meio século experimentando o doce sabor', INT(10), 'do triunfo, o gosto amargo da derrota...'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_vibrate", [FLOAT(0.03999999165534973), FLOAT(0.03999999165534973), FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), FLOAT(0.019999995827674866), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(11131), '<#E_6#M_4#B_0>', '<S6>E nunca vou desistir dessa vida!', INT(10), 'Então nunca mais mexam com a velha', INT(10), 'vigarista, ouviram bem?!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.20199966430664), FLOAT(-0.7139999866485596), FLOAT(-1.2929997444152832), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(14.148998260498047), FLOAT(2.3559999465942383), FLOAT(-7.288999557495117), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(38.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.148998260498047), FLOAT(0.995999813079834), FLOAT(-1.2899999618530273), INT(3), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(41445), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(14.090999603271484), FLOAT(0.08199998736381531), FLOAT(-13.545997619628906), FLOAT(346.304931640625)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(14.974998474121094), FLOAT(0.09999999403953552), FLOAT(-12.937999725341797), FLOAT(336.9208984375)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(13.1719970703125), FLOAT(0.06299999356269836), FLOAT(-12.004997253417969), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(12.174999237060547), FLOAT(0.04399999976158142), FLOAT(-13.74899673461914), FLOAT(8.190998077392578)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(11.527999877929688), FLOAT(0.03099999576807022), FLOAT(-13.154998779296875), FLOAT(12.376998901367188)])
    CallFunction("CHR_SHOW", [INT(40501)])
    CallFunction("CHR_SHOW", [INT(40502)])
    CallFunction("CHR_SHOW", [INT(40503)])
    CallFunction("CHR_SHOW", [INT(40504)])
    CallFunction("chr_set_stealth", [INT(40501), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40502), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40503), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40504), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(11131), FLOAT(14.227996826171875), FLOAT(0.06599998474121094), FLOAT(-0.7969999313354492), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(13.131999969482422), FLOAT(0.026000000536441803), FLOAT(-3.3989992141723633), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40502), FLOAT(16.31299591064453), FLOAT(0.0729999840259552), FLOAT(-2.221999168395996), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40503), FLOAT(11.57699966430664), FLOAT(-0.0019999993965029716), FLOAT(-0.46999990940093994), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40504), FLOAT(15.638999938964844), FLOAT(0.04899999499320984), FLOAT(0.4609999656677246), FLOAT(180.0)])
    CallFunction("chr_set_stealth", [INT(40501), INT(0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_stealth", [INT(40502), INT(0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_stealth", [INT(40503), INT(0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_stealth", [INT(40504), INT(0), INT(1), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(13.035999298095703), FLOAT(0.9219999313354492), FLOAT(-9.567996978759766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.988998413085938), FLOAT(-5.58599853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.948999404907227), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("sound_play_battle_bgmset", [INT(40), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("PARTY_ANI_ARMED", [FLOAT(0.04999999701976776)])
    Command("Cmd_text_06", [INT(23), '<#E_E#M_2#B_0>', '<KR>Ah, você só pode estar de brincadeira!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_2#B_0>', '<K>Sabia que ela tava tramando alguma coisa!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_2#M_0#B_0>', '<KR>Não tinha percebido que você tinha se preparado', INT(10), 'para a ocasião.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11131), '<#E_6#M_4#B_0>', '<K>Só mais alguns produtos da Zecht Arms do mercado', INT(10), 'negro! Agora, não estraguem tudo, robôs!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_2#B_0>', '<KR>Eu me recuso a perder...!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0>', '<K>Vamos. Vamos acabar com isso!'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x159ac
    set_current_function("QSK301_04_00_END")
    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_QSK301_04_00', UNDEF(0x0), 'btl_QSK301_04_00', UNDEF(0x0)],
    )

#Instructions QSK301_04_00_END

    CallFunction("StopMapLoop", [])
    CallFunction("EVENT_END_BTL", ['BT_AREA_QSK301_04_00', 'btl_QSK301_04_00', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x159eb
    set_current_function("QSK301_04_01")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(7525), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.725997924804688), UNDEF(0x0), FLOAT(0.7269999980926514), UNDEF(0x0), FLOAT(-5.691999435424805), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.678999900817871), UNDEF(0x0), FLOAT(-154.8609619140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.719999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'battle_sys/die04', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'battle_sys/die03', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'map/a1005_11c', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'battle_sys/arts_aria1', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar060', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'equ0300_c08', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(15.115997314453125), UNDEF(0x0), FLOAT(0.085999995470047), UNDEF(0x0), FLOAT(-13.770999908447266), UNDEF(0x0), FLOAT(346.304931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(16.0), UNDEF(0x0), FLOAT(0.10099998116493225), UNDEF(0x0), FLOAT(-13.16299819946289), UNDEF(0x0), FLOAT(336.9208984375), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(14.196998596191406), UNDEF(0x0), FLOAT(0.06099998950958252), UNDEF(0x0), FLOAT(-12.229999542236328), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(13.199996948242188), UNDEF(0x0), FLOAT(0.04399999976158142), UNDEF(0x0), FLOAT(-13.9739990234375), UNDEF(0x0), FLOAT(8.190998077392578), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(12.552997589111328), UNDEF(0x0), FLOAT(0.023999996483325958), UNDEF(0x0), FLOAT(-13.379997253417969), UNDEF(0x0), FLOAT(12.376998901367188), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), FLOAT(14.229000091552734), UNDEF(0x0), FLOAT(0.06599998474121094), UNDEF(0x0), FLOAT(-5.597999572753906), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(15.565998077392578), UNDEF(0x0), FLOAT(0.09199997782707214), UNDEF(0x0), FLOAT(-4.7089996337890625), UNDEF(0x0), FLOAT(122.55599975585938), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0), FLOAT(11.334999084472656), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), FLOAT(-16.96399688720703), UNDEF(0x0), FLOAT(120.71298217773438), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(13.265998840332031), UNDEF(0x0), FLOAT(0.05499999225139618), UNDEF(0x0), FLOAT(4.623998641967773), UNDEF(0x0), FLOAT(21.225997924804688), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(11131), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(11131), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(11131), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(11131), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(11131), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), INT(40801), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(15.565998077392578), UNDEF(0x0), FLOAT(0.09199997782707214), UNDEF(0x0), FLOAT(-4.7089996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.83599853515625), UNDEF(0x0), FLOAT(0.7269999980926514), UNDEF(0x0), FLOAT(-5.743000030517578), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(42040), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(42078), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(2503), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(15.565998077392578), UNDEF(0x0), FLOAT(0.09199997782707214), UNDEF(0x0), FLOAT(-4.7089996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.520000457763672), UNDEF(0x0), FLOAT(0.11699998378753662), UNDEF(0x0), FLOAT(-4.678998947143555), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.80199432373047), UNDEF(0x0), FLOAT(-36.08099365234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7239999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(15.565998077392578), UNDEF(0x0), FLOAT(0.09199997782707214), UNDEF(0x0), FLOAT(-4.7089996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7039999961853027), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(42040), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(42078), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(41623), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(41198), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(15.565998077392578), UNDEF(0x0), FLOAT(0.09199997782707214), UNDEF(0x0), FLOAT(-4.7089996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), '<K>My trump card! How dare you!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.16299819946289), UNDEF(0x0), FLOAT(1.5969996452331543), UNDEF(0x0), FLOAT(-12.229999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8989992141723633), UNDEF(0x0), FLOAT(178.32696533203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.054999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "That's checkmate, Magisa. And...", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.246997833251953), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(-12.267997741699219), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8429999351501465), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(1049), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(14.196998596191406), UNDEF(0x0), FLOAT(1.060999870300293), UNDEF(0x0), FLOAT(-12.229999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAria', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(1050), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlArts', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.173999786376953), UNDEF(0x0), FLOAT(1.984999656677246), UNDEF(0x0), FLOAT(4.577999114990234), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.991996765136719), UNDEF(0x0), FLOAT(-21.732994079589844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.979000091552734), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), FLOAT(14.229000091552734), UNDEF(0x0), FLOAT(0.06599998474121094), UNDEF(0x0), FLOAT(-5.597999572753906), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(41198), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(42052), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(13.670997619628906), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.667999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(13.03799819946289), UNDEF(0x0), FLOAT(0.05499999225139618), UNDEF(0x0), FLOAT(4.036998748779297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.67300033569336), UNDEF(0x0), FLOAT(0.9459998607635498), UNDEF(0x0), FLOAT(-4.675998687744141), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.13499999046325684), UNDEF(0x0), FLOAT(-24.785995483398438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.734999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.605998992919922), UNDEF(0x0), FLOAT(0.9459998607635498), UNDEF(0x0), FLOAT(-4.705999374389648), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(42052), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.525997161865234), UNDEF(0x0), FLOAT(0.7269999980926514), UNDEF(0x0), FLOAT(-5.3339996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9079999923706055), UNDEF(0x0), FLOAT(-164.93499755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9419999122619629), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_8#M_6#B_0>', UNDEF(0x0), 'Ah...!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E[I]#M_6#B_0>', UNDEF(0x0), 'My business... The molds I worked so hard on...!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), INT(-45), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), '#E[9]#M[F]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(42052), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.39999771118164), UNDEF(0x0), FLOAT(1.0920000076293945), UNDEF(0x0), FLOAT(-12.514999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.828998565673828), UNDEF(0x0), FLOAT(-175.47296142578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3359994888305664), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), FLOAT(105.22897338867188), UNDEF(0x0), FLOAT(2.7739992141723633), UNDEF(0x0), FLOAT(65.94497680664062), UNDEF(0x0), FLOAT(53.261993408203125), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), '#E_K#M[F]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_4#M_4#B_0>', UNDEF(0x0), "<KR>Phew, what a relief! Though I can't say I'm a fan of", UNDEF(0x0), INT(10), UNDEF(0x0), "the whole 'setting everything on fire' bit...", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<KR>Yeah. I mean, I know they were all just counterfeits,', UNDEF(0x0), INT(10), UNDEF(0x0), "but...shouldn't we have at least collected a few as", UNDEF(0x0), INT(10), UNDEF(0x0), 'evidence?', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<K>Well, it's not as if we're the police. We've no real", UNDEF(0x0), INT(10), UNDEF(0x0), 'obligation to do anything more than what was', UNDEF(0x0), INT(10), UNDEF(0x0), 'requested of us.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>That being said, dealing with her would also fall', UNDEF(0x0), INT(10), UNDEF(0x0), 'under—', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(42052), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.605998992919922), UNDEF(0x0), FLOAT(0.9459998607635498), UNDEF(0x0), FLOAT(-4.705999374389648), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.13499999046325684), UNDEF(0x0), FLOAT(-24.785995483398438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.734999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(14.681999206542969), UNDEF(0x0), FLOAT(0.07999998331069946), UNDEF(0x0), FLOAT(-13.753997802734375), UNDEF(0x0), FLOAT(51.75999450683594), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(15.336997985839844), UNDEF(0x0), FLOAT(0.08699998259544373), UNDEF(0x0), FLOAT(-14.106998443603516), UNDEF(0x0), FLOAT(51.75999450683594), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(14.668998718261719), UNDEF(0x0), FLOAT(0.07199999690055847), UNDEF(0x0), FLOAT(-12.828998565673828), UNDEF(0x0), FLOAT(51.75999450683594), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(13.876998901367188), UNDEF(0x0), FLOAT(0.052000001072883606), UNDEF(0x0), FLOAT(-12.764999389648438), UNDEF(0x0), FLOAT(51.75999450683594), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(13.619998931884766), UNDEF(0x0), FLOAT(0.041999995708465576), UNDEF(0x0), FLOAT(-12.218997955322266), UNDEF(0x0), FLOAT(51.75999450683594), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), FLOAT(40.01399230957031), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-36.368988037109375), UNDEF(0x0), FLOAT(177.3699951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.750999450683594), UNDEF(0x0), FLOAT(0.9509999752044678), UNDEF(0x0), FLOAT(-5.303998947143555), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.02699999511241913), UNDEF(0x0), FLOAT(-46.71099853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.75), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.928997039794922), UNDEF(0x0), FLOAT(0.9609999656677246), UNDEF(0x0), FLOAT(-4.411998748779297), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1839999556541443), UNDEF(0x0), FLOAT(3.6309995651245117), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7819995880126953), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), FLOAT(42.27099609375), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-85.49697875976562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.254997253417969), UNDEF(0x0), FLOAT(1.375999927520752), UNDEF(0x0), FLOAT(-13.722999572753906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.093997955322266), UNDEF(0x0), FLOAT(2.1009998321533203), UNDEF(0x0), FLOAT(-12.795997619628906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.07699966430664), UNDEF(0x0), FLOAT(2.052000045776367), UNDEF(0x0), FLOAT(-14.954998016357422), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(11131), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(11131), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(11131), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(11131), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(11131), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(42052), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(42.13398742675781), UNDEF(0x0), FLOAT(1.4479999542236328), UNDEF(0x0), FLOAT(-83.45599365234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.466999053955078), UNDEF(0x0), FLOAT(161.8800048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3129997253417969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), "<KR>O-Over there...! How'd she move so fast?!", UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), INT(332), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyu', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), "I'll get you back for this some day, you brats! Mark", UNDEF(0x0), INT(10), UNDEF(0x0), 'my words!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "<K>W-Wait a minute! Ignorin' that hokey parting", UNDEF(0x0), INT(10), UNDEF(0x0), 'threat—', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<KR>Do you seriously plan on running through the desert?!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Course I do! Remember what I said before?!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(41.96099853515625), UNDEF(0x0), FLOAT(1.4879999160766602), UNDEF(0x0), FLOAT(-83.72897338867188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.4019994735717773), UNDEF(0x0), FLOAT(-173.43695068359375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0879998207092285), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9059998989105225), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(13.877998352050781), UNDEF(0x0), FLOAT(0.05900000035762787), UNDEF(0x0), FLOAT(-14.379997253417969), UNDEF(0x0), FLOAT(157.88800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(13.356998443603516), UNDEF(0x0), FLOAT(0.04899999499320984), UNDEF(0x0), FLOAT(-14.910999298095703), UNDEF(0x0), FLOAT(157.88800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(14.770999908447266), UNDEF(0x0), FLOAT(0.07699999213218689), UNDEF(0x0), FLOAT(-14.625), UNDEF(0x0), FLOAT(157.88800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(15.051998138427734), UNDEF(0x0), FLOAT(0.08199998736381531), UNDEF(0x0), FLOAT(-13.881999969482422), UNDEF(0x0), FLOAT(157.88800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(15.647998809814453), UNDEF(0x0), FLOAT(0.09399998188018799), UNDEF(0x0), FLOAT(-13.785999298095703), UNDEF(0x0), FLOAT(157.88800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), "<S6>As long as there's ground beneath my", UNDEF(0x0), INT(10), UNDEF(0x0), "feet, there'll always be somewhere", UNDEF(0x0), INT(10), UNDEF(0x0), 'for me to run!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E[7]#M_6#B_0>', UNDEF(0x0), "<S6>Ored, the East—I'll even run to the", UNDEF(0x0), INT(10), UNDEF(0x0), 'very ends of the world!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11131), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), '<S6>Remember this, scum: the way of the', UNDEF(0x0), INT(10), UNDEF(0x0), 'counterfeiter will never die!', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(41.96099853515625), UNDEF(0x0), FLOAT(1.4879999160766602), UNDEF(0x0), FLOAT(-83.72897338867188), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.022998809814453), UNDEF(0x0), FLOAT(166.35797119140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9059998989105225), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), FLOAT(165.41400146484375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), FLOAT(55.464996337890625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-140.98699951171875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.019996643066406), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(-16.749000549316406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4489994049072266), UNDEF(0x0), FLOAT(168.70794677734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.104999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.006999969482422), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(11131), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.757999420166016), UNDEF(0x0), FLOAT(1.179999828338623), UNDEF(0x0), FLOAT(-14.712997436523438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.921998977661133), UNDEF(0x0), FLOAT(-50.308990478515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8219995498657227), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYubisasiMaeEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.799999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_N#M_2#B_0>', UNDEF(0x0), '<KR>...Should we go after her?', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAtamakaki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), "<K>Seeing as we've still got more important business to", UNDEF(0x0), INT(10), UNDEF(0x0), "take care of, I'm gonna say no.", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[G]#e[5]#M_4#B_0>', UNDEF(0x0), "<K>Plus, if she keeps heading straight, she'll make it to", UNDEF(0x0), INT(10), UNDEF(0x0), 'the capital...where Arkride will deal with it. Probably.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), "<K>Oh. Is this what they call 'passing the buck'?", UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "<KR>Honestly, even if we did catch her, she'd probably just", UNDEF(0x0), INT(10), UNDEF(0x0), 'escape again.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_A#M_2#B_0>', UNDEF(0x0), '<KR>And, anyway, if she really does end up running', UNDEF(0x0), INT(10), UNDEF(0x0), "through the desert, I doubt we'll have to worry about", UNDEF(0x0), INT(10), UNDEF(0x0), 'her ever again.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMegane', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<K>I wouldn't be so sure. After all, it seems she truly is, as", UNDEF(0x0), INT(10), UNDEF(0x0), "the kids say, the 'real deal.' Ironic, considering she's a", UNDEF(0x0), INT(10), UNDEF(0x0), 'purveyor of counterfeit goods.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_N#M_2#B_0>', UNDEF(0x0), '<KR>All right, no need to be such a wise guy.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Utterly exhausted, Kevin and company returned to', UNDEF(0x0), INT(10), UNDEF(0x0), 'Tharbad.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>They then made their way to the Moulin, where they', UNDEF(0x0), INT(10), UNDEF(0x0), "reported what they'd learned of the situation to their", UNDEF(0x0), INT(10), UNDEF(0x0), 'client.', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSK301_04_01

    CallFunction("EVENT_BEGIN", [INT(7525)])
    CallFunction("sound_set_voice_volume", [INT(23), FLOAT(-60.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(14.725997924804688), FLOAT(0.7269999980926514), FLOAT(-5.691999435424805), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.678999900817871), FLOAT(-154.8609619140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.719999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'battle_sys/die04', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'battle_sys/die03', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'map/a1005_11c', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3004), 'battle_sys/arts_aria1', INT(0)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(11131), '', '', INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar060', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'equ0300_c08', '', INT(0)])
    CallFunction("chr_create", [INT(20002), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11131), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20002), INT(0), INT(0)])
    CallFunction("map_reset_loop_move", [])
    CallFunction("chr_set_pos", [INT(17), FLOAT(15.115997314453125), FLOAT(0.085999995470047), FLOAT(-13.770999908447266), FLOAT(346.304931640625)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(16.0), FLOAT(0.10099998116493225), FLOAT(-13.16299819946289), FLOAT(336.9208984375)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(14.196998596191406), FLOAT(0.06099998950958252), FLOAT(-12.229999542236328), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(13.199996948242188), FLOAT(0.04399999976158142), FLOAT(-13.9739990234375), FLOAT(8.190998077392578)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(12.552997589111328), FLOAT(0.023999996483325958), FLOAT(-13.379997253417969), FLOAT(12.376998901367188)])
    CallFunction("chr_set_pos", [INT(11131), FLOAT(14.229000091552734), FLOAT(0.06599998474121094), FLOAT(-5.597999572753906), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(15.565998077392578), FLOAT(0.09199997782707214), FLOAT(-4.7089996337890625), FLOAT(122.55599975585938)])
    CallFunction("chr_set_pos", [INT(20002), FLOAT(11.334999084472656), FLOAT(0.0009999996982514858), FLOAT(-16.96399688720703), FLOAT(120.71298217773438)])
    CallFunction("chr_set_pos", [INT(40862), FLOAT(13.265998840332031), FLOAT(0.05499999225139618), FLOAT(4.623998641967773), FLOAT(21.225997924804688)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvBtlWait', INT(0)])
    Command("SetAnimation", [INT(17), INT(3), 'AniAttachWeapon', INT(0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvBtlWait', INT(0)])
    Command("SetAnimation", [INT(18), INT(3), 'AniAttachWeapon', INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvBtlWait', INT(0)])
    Command("SetAnimation", [INT(23), INT(3), 'AniAttachWeapon', INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvBtlWait', INT(0)])
    Command("SetAnimation", [INT(24), INT(3), 'AniAttachWeapon', INT(0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvKintyoLoop', INT(0)])
    Command("SetAnimation", [INT(11131), INT(2), 'AniEvKintyo2Loop', INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(11131), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(18), INT(11131), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(23), INT(11131), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(24), INT(11131), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(173), INT(11131), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(11131), INT(40801), FLOAT(0.0)])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11131), '#E_2#M_2#B_0'])
    CallFunction("chr_play_animeclip", [INT(40801), 'close', INT(0), INT(0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(-2), FLOAT(15.565998077392578), FLOAT(0.09199997782707214), FLOAT(-4.7089996337890625), INT(0), INT(0), INT(0), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552)])
    CallFunction("camera_lookat", [FLOAT(14.83599853515625), FLOAT(0.7269999980926514), FLOAT(-5.743000030517578), FLOAT(2.0), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("sound_play_se", [INT(42040), FLOAT(0.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42078), FLOAT(0.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(2503), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(-2), FLOAT(15.565998077392578), FLOAT(0.09199997782707214), FLOAT(-4.7089996337890625), INT(0), INT(0), INT(0), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(15.520000457763672), FLOAT(0.11699998378753662), FLOAT(-4.678998947143555), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(31.80199432373047), FLOAT(-36.08099365234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7239999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(-2), FLOAT(15.565998077392578), FLOAT(0.09199997782707214), FLOAT(-4.7089996337890625), INT(0), INT(0), INT(0), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552)])
    CallFunction("camera_distance", [FLOAT(0.7039999961853027), FLOAT(2.0), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_stop_se", [INT(42040), FLOAT(0.5)])
    CallFunction("sound_stop_se", [INT(42078), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41623), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41198), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3002), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(-2), FLOAT(15.565998077392578), FLOAT(0.09199997782707214), FLOAT(-4.7089996337890625), INT(0), INT(0), INT(0), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(40801), FLOAT(0.0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(2.0)])
    Command("Cmd_text_06", [INT(11131), '<#E_6#M_2#B_0>', '<K>Minha carta na manga! Como se atrevem!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(14.16299819946289), FLOAT(1.5969996452331543), FLOAT(-12.229999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.8989992141723633), FLOAT(178.32696533203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.054999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(23), '<#E_6#M_2#B_0>', 'É xeque-mate, Magisa. E...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(14.246997833251953), FLOAT(1.3999996185302734), FLOAT(-12.267997741699219), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8429999351501465), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(1049), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3004), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(-2), FLOAT(14.196998596191406), FLOAT(1.060999870300293), FLOAT(-12.229999542236328), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvBtlAria'])
    CallFunction("chr_face", [INT(23), '#E[1]#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(1050), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvBtlArts'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(13.173999786376953), FLOAT(1.984999656677246), FLOAT(4.577999114990234), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.991996765136719), FLOAT(-21.732994079589844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.979000091552734), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(11131), FLOAT(14.229000091552734), FLOAT(0.06599998474121094), FLOAT(-5.597999572753906), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(11131), INT(40862), FLOAT(0.0)])
    Command("SetAnimation", [INT(11131), INT(2), 'AniEvSquatLoop', INT(0)])
    CallFunction("chr_face", [INT(11131), '#E_8#M_2#B_0'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvBtlWait', INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(3004), INT(0), FLOAT(0.0)])
    CallFunction("effect_release", [INT(65535), INT(3004), INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(40862), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(18), INT(40862), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(23), INT(40862), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(24), INT(40862), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(173), INT(40862), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_vibrate", [FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41198), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42052), FLOAT(-4.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3002), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(-2), FLOAT(13.670997619628906), FLOAT(0.0), FLOAT(5.667999267578125), INT(0), INT(0), INT(0), INT(2), INT(2), INT(2)])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(-2), FLOAT(13.03799819946289), FLOAT(0.05499999225139618), FLOAT(4.036998748779297), INT(0), INT(0), INT(0), INT(2), INT(2), INT(2)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("camera_lookat", [FLOAT(14.67300033569336), FLOAT(0.9459998607635498), FLOAT(-4.675998687744141), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.13499999046325684), FLOAT(-24.785995483398438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.734999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.605998992919922), FLOAT(0.9459998607635498), FLOAT(-4.705999374389648), FLOAT(2.0), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(42052), FLOAT(-10.0), FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(14.525997161865234), FLOAT(0.7269999980926514), FLOAT(-5.3339996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.9079999923706055), FLOAT(-164.93499755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9419999122619629), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(11131), '<#E_8#M_6#B_0>', 'Ah...!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11131), '<#E[I]#M_6#B_0>', 'Meu negócio... Os moldes em que trabalhei tanto...!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(11131), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(11131), INT(-45), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(11131), '#E[9]#M[F]#B_0'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("sound_set_se_volume", [INT(42052), FLOAT(-60.0), FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(14.39999771118164), FLOAT(1.0920000076293945), FLOAT(-12.514999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.828998565673828), FLOAT(-175.47296142578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.3359994888305664), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(11131), FLOAT(105.22897338867188), FLOAT(2.7739992141723633), FLOAT(65.94497680664062), FLOAT(53.261993408203125)])
    Command("SetAnimation", [INT(11131), INT(2), 'AniEvWait', INT(0)])
    CallFunction("chr_look_dir", [INT(11131), INT(0), INT(0), FLOAT(0.0)])
    CallFunction("chr_face", [INT(11131), '#E_K#M[F]#B_0'])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvKintyoEnd'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(18), INT(173), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(18), '#E_0#M_4#B_0'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_chr", [INT(173), INT(18), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(173), '#E_0#M_4#B_0'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_face", [INT(23), '#E[1]#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(18), '<#E_4#M_4#B_0>', '<KR>Ufa, que alívio! Mas não posso dizer que sou fã dessa', INT(10), 'parte de "botar fogo em tudo"...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(17), INT(23), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_2#B_0>', '<KR>Pois é. Digo, sei que eram só falsificações, mas...', INT(10), 'não devíamos ter pegado pelo menos algumas', INT(10), 'como evidência?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(24), INT(17), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', '<K>Bom, não é como se fôssemos a polícia. Não temos', INT(10), 'obrigação de fazer nada além do que nos', INT(10), 'pediram.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(24), INT(40862), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', '<K>Dito isso, lidar com ela também cairia', INT(10), 'sob—'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_BIKHATE", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(17), '#E_4#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(40862), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKHATE", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(18), '#E_4#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(18), INT(40862), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKHATE", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(23), '#E_4#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(23), INT(40862), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKHATE", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(24), '#E_4#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(24), INT(40862), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKHATE", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(173), '#E_4#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(173), INT(40862), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("sound_set_se_volume", [INT(42052), FLOAT(-12.0), FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(14.605998992919922), FLOAT(0.9459998607635498), FLOAT(-4.705999374389648), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.13499999046325684), FLOAT(-24.785995483398438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.734999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(14.681999206542969), FLOAT(0.07999998331069946), FLOAT(-13.753997802734375), FLOAT(51.75999450683594)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(15.336997985839844), FLOAT(0.08699998259544373), FLOAT(-14.106998443603516), FLOAT(51.75999450683594)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(14.668998718261719), FLOAT(0.07199999690055847), FLOAT(-12.828998565673828), FLOAT(51.75999450683594)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(13.876998901367188), FLOAT(0.052000001072883606), FLOAT(-12.764999389648438), FLOAT(51.75999450683594)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(13.619998931884766), FLOAT(0.041999995708465576), FLOAT(-12.218997955322266), FLOAT(51.75999450683594)])
    CallFunction("chr_set_pos", [INT(11131), FLOAT(40.01399230957031), FLOAT(0.20099997520446777), FLOAT(-36.368988037109375), FLOAT(177.3699951171875)])
    CallFunction("camera_lookat", [FLOAT(13.750999450683594), FLOAT(0.9509999752044678), FLOAT(-5.303998947143555), FLOAT(1.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.02699999511241913), FLOAT(-46.71099853515625), FLOAT(-0.0), FLOAT(1.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.75), FLOAT(1.0), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("camera_lookat", [FLOAT(15.928997039794922), FLOAT(0.9609999656677246), FLOAT(-4.411998748779297), FLOAT(2.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.1839999556541443), FLOAT(3.6309995651245117), FLOAT(-0.0), FLOAT(2.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7819995880126953), FLOAT(2.0), INT(3), INT(-1)])
    CallFunction("chr_move_to", [INT(11131), FLOAT(42.27099609375), FLOAT(0.20099997520446777), FLOAT(-85.49697875976562), multiply(FLOAT(2.0), INT(4)), INT(3), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(15.254997253417969), FLOAT(1.375999927520752), FLOAT(-13.722999572753906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(13.093997955322266), FLOAT(2.1009998321533203), FLOAT(-12.795997619628906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.07699966430664), FLOAT(2.052000045776367), FLOAT(-14.954998016357422), INT(3), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(17), INT(11131), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(18), INT(11131), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(23), INT(11131), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(24), INT(11131), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(173), INT(11131), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("screen_dof_set_focus_chr", [INT(11131), '', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.5), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(42052), FLOAT(-60.0), FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(42.13398742675781), FLOAT(1.4479999542236328), FLOAT(-83.45599365234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.466999053955078), FLOAT(161.8800048828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3129997253417969), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(173), '<#E_E#M_2#B_0>', '<KR>A-Ali...! Como ela se moveu tão rápido?!'])
    CallFunction("chr_wait_move", [INT(11131)])
    CallFunction("chr_turn_to", [INT(11131), INT(332), FLOAT(230.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(11131), INT(17), FLOAT(0.2999999523162842)])
    CallFunction("chr_wait_turn", [INT(11131)])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(11131), INT(2), 'AniEvGyu'])
    Command("Cmd_text_06", [INT(11131), '<#E_6#M_6#B_0>', 'Eu vou me vingar de vocês um dia, pirralhos! Escrevam', INT(10), 'o que eu digo!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTeburiRyote'])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_2#B_0>', '<K>E-Espera um pouco! Ignorando essa ameaça', INT(10), 'cafona de despedida—'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_2#B_0>', '<KR>Você planeja mesmo correr pelo deserto?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11131), '<#E_2#M_2#B_0>', 'Claro que sim! Lembram do que eu disse antes?!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(41.96099853515625), FLOAT(1.4879999160766602), FLOAT(-83.72897338867188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.4019994735717773), FLOAT(-173.43695068359375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0879998207092285), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9059998989105225), INT(2), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(13.877998352050781), FLOAT(0.05900000035762787), FLOAT(-14.379997253417969), FLOAT(157.88800048828125)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(13.356998443603516), FLOAT(0.04899999499320984), FLOAT(-14.910999298095703), FLOAT(157.88800048828125)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(14.770999908447266), FLOAT(0.07699999213218689), FLOAT(-14.625), FLOAT(157.88800048828125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(15.051998138427734), FLOAT(0.08199998736381531), FLOAT(-13.881999969482422), FLOAT(157.88800048828125)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(15.647998809814453), FLOAT(0.09399998188018799), FLOAT(-13.785999298095703), FLOAT(157.88800048828125)])
    Command("SetAnimation", [INT(11131), INT(2), 'AniEvKintyoTeburi'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_vibrate", [FLOAT(0.019999995827674866), FLOAT(0.019999995827674866), INT(0), INT(0), FLOAT(0.5), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(11131), '<#E_6#M_6#B_0>', '<S6>Enquanto houver chão sob os meus', INT(10), 'pés, sempre haverá um lugar', INT(10), 'pra eu correr!'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_vibrate", [FLOAT(0.0), FLOAT(0.0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    Command("SetAnimation", [INT(11131), INT(2), 'AniEvKintyoTeburi'])
    Command("Cmd_text_06", [INT(11131), '<#E[7]#M_6#B_0>', '<S6>Ored, o Leste... vou correr até os', INT(10), 'confins do mundo!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11131), '<#E_2#M_4#B_0>', '<S6>Lembrem disso, escória: o caminho do', INT(10), 'falsificador nunca vai morrer!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(41.96099853515625), FLOAT(1.4879999160766602), FLOAT(-83.72897338867188), INT(2), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.022998809814453), FLOAT(166.35797119140625), FLOAT(-0.0), INT(2), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9059998989105225), INT(2), INT(3), INT(-1)])
    CallFunction("chr_look_reset", [INT(11131), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to", [INT(11131), FLOAT(165.41400146484375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(11131)])
    CallFunction("chr_move_to", [INT(11131), FLOAT(55.464996337890625), FLOAT(0.20099997520446777), FLOAT(-140.98699951171875), multiply(FLOAT(2.0), INT(3)), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(16.019996643066406), FLOAT(1.3329997062683105), FLOAT(-16.749000549316406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.4489994049072266), FLOAT(168.70794677734375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.104999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.006999969482422), INT(2), INT(3), INT(-1)])
    CallFunction("screen_dof_set_focus_chr", [INT(11131), '', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.5), INT(3)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_chr", [INT(23), '', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.5), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.757999420166016), FLOAT(1.179999828338623), FLOAT(-14.712997436523438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.921998977661133), FLOAT(-50.308990478515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.8219995498657227), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("EMO_TEN", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(17), '#E_8#M_2#B_0'])
    CallFunction("EMO_TEN", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(18), '#E_8#M_2#B_0'])
    CallFunction("EMO_TEN", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(23), '#E_8#M_2#B_0'])
    CallFunction("EMO_TEN", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(24), '#E_E#M_2#B_0'])
    CallFunction("EMO_TEN", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(173), '#E_E#M_2#B_0'])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvYubisasiMaeEnd'])
    CallFunction("wait", [FLOAT(1.799999713897705)])
    Command("Cmd_text_06", [INT(18), '<#E_N#M_2#B_0>', '<KR>...Devemos ir atrás dela?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvAtamakaki'])
    Command("Cmd_text_06", [INT(23), '<#E[9]#M_0#B_0>', '<K>Como ainda temos assuntos mais importantes pra', INT(10), 'resolver, vou dizer que não.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[G]#e[5]#M_4#B_0>', '<K>Além disso, se ela seguir reto, vai chegar na', INT(10), 'capital... onde o Arkride vai lidar com isso. Provavelmente.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(173), INT(23), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(173), '<#E_E#M_2#B_0>', '<K>Ah. É isso que chamam de "tirar o corpo fora"?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(17), '<#E[9]#M_2#B_0>', '<KR>Sinceramente, mesmo se a gente pegasse ela, ela', INT(10), 'provavelmente escaparia de novo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_A#M_2#B_0>', '<KR>E, de qualquer forma, se ela realmente correr', INT(10), 'pelo deserto, duvido que a gente tenha que se preocupar', INT(10), 'com ela novamente.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvMegane'])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', '<K>Eu não teria tanta certeza. Afinal, parece que ela é,', INT(10), 'como dizem os jovens, "autêntica". Irônico,', INT(10), 'considerando que ela vende produtos falsificados.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(23), INT(24), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(23), '<#E_N#M_2#B_0>', '<KR>Tá bom, não precisa ser tão espertinho.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Totalmente exaustos, Kevin e companhia voltaram para', INT(10), 'Tharbad.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Eles então foram até o Moulin, onde', INT(10), 'relataram o que descobriram da situação ao', INT(10), 'cliente.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18ce7
    set_current_function("QSK301_04_01_END")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSK301_04_01_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18d0b
    set_current_function("Insa_08c")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(9209), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0125', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5122', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0126', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point1', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point4', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(-0.2999999523162842), UNDEF(0x0), FLOAT(-0.3359999656677246), UNDEF(0x0), FLOAT(0.03899998962879181), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniLightOff', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.9829998016357422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0199995040893555), UNDEF(0x0), FLOAT(0.6099998950958252), UNDEF(0x0), FLOAT(0.09000000357627869), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.89999771118164), UNDEF(0x0), FLOAT(72.29998779296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2899999618530273), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9600000381469727), UNDEF(0x0), FLOAT(0.6099998950958252), UNDEF(0x0), FLOAT(-0.1499999761581421), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.199996948242188), UNDEF(0x0), FLOAT(42.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.420000076293945), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions Insa_08c

    CallFunction("EVENT_BEGIN", [INT(9209)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", add(INT(40000), INT(103)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'veh0004', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0125', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr5122', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_3"), 'chr0126', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point1', LoadVar("VAR_1"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point2', LoadVar("VAR_2"), INT(0), INT(0), FLOAT(0.0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point4', LoadVar("VAR_3"), FLOAT(-0.2999999523162842), FLOAT(-0.3359999656677246), FLOAT(0.03899998962879181)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniRun', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniLightOff', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv55010', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniSitWait', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(1.9829998016357422), INT(0), INT(0), INT(0)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(2.0199995040893555), FLOAT(0.6099998950958252), FLOAT(0.09000000357627869), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.89999771118164), FLOAT(72.29998779296875), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.2899999618530273), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.9600000381469727), FLOAT(0.6099998950958252), FLOAT(-0.1499999761581421), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.199996948242188), FLOAT(42.5), FLOAT(0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.420000076293945), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(5), INT(3), INT(-1)])
    CallFunction("wait", [INT(5)])

    Label("Loc_35")

    JumpWhenFalse("Loc_34", INT(1))
    CallFunction("wait", [INT(1)])
    JUMP('Loc_35')

    Label("Loc_34")

    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    POP(16)
    Return()

    compile()

script()