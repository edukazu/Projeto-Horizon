from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "poker",
	varin= [],
	varout= [],
    )
    add_function(
	name= "Poker_Help",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x3c8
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
#original file addr: 0x3d5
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
#original file addr: 0x3eb
    set_current_function("Poker_Help")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Poker Guide', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The player plays against the dealer one on one.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Five tokens are required for each game.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>52 playing cards are used, excluding the jokers.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Choose five cards from the three on the table and', UNDEF(0x0), INT(10), UNDEF(0x0), 'the three in hand. The highest hand will win.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The cards can be exchanged only once, and the match', UNDEF(0x0), INT(10), UNDEF(0x0), 'will begin when the player chooses which cards to', UNDEF(0x0), INT(10), UNDEF(0x0), '<C1>keep and selects CHANGE.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>If the player wins, they can walk away with the prize', UNDEF(0x0), INT(10), UNDEF(0x0), 'money or they can continue playing.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The more winning stars received, the higher the', UNDEF(0x0), INT(10), UNDEF(0x0), 'reward.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Obtain seven stars to get the maximum prize money.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>By selecting RAISE before the match, ten tokens', UNDEF(0x0), INT(10), UNDEF(0x0), 'will be consumed, and one additional star can be', UNDEF(0x0), INT(10), UNDEF(0x0), '<C1>earned upon victory.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>By selecting FOLD before the match, ten tokens', UNDEF(0x0), INT(10), UNDEF(0x0), 'will be consumed, and the cards on the table and in', UNDEF(0x0), INT(10), UNDEF(0x0), '<C1>hand will be redealt. This can only be done once.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Poker_Help

    Command("Cmd_text_08", [INT(65535), '<C1>Poker Guide', INT(22)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    Command("Cmd_text_08", [INT(65535), '<C1>The player plays against the dealer one on one.', INT(10), 'Five tokens are required for each game.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>52 playing cards are used, excluding the jokers.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Choose five cards from the three on the table and', INT(10), 'the three in hand. The highest hand will win.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>The cards can be exchanged only once, and the match', INT(10), 'will begin when the player chooses which cards to', INT(10), '<C1>keep and selects CHANGE.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>If the player wins, they can walk away with the prize', INT(10), 'money or they can continue playing.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>The more winning stars received, the higher the', INT(10), 'reward.', INT(10), 'Obtain seven stars to get the maximum prize money.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>By selecting RAISE before the match, ten tokens', INT(10), 'will be consumed, and one additional star can be', INT(10), '<C1>earned upon victory.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>By selecting FOLD before the match, ten tokens', INT(10), 'will be consumed, and the cards on the table and in', INT(10), '<C1>hand will be redealt. This can only be done once.', INT(22)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()