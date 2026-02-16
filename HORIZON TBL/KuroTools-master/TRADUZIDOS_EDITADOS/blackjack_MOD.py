from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "blackjack",
	varin= [],
	varout= [],
    )
    add_function(
	name= "BlackJack_Help",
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
#original file addr: 0x47c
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
#original file addr: 0x489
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
#original file addr: 0x49f
    set_current_function("BlackJack_Help")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Guia de Blackjack', UNDEF(0x0), INT(22), UNDEF(0x0)],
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
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>O jogador joga contra o dealer um a um.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Cinco fichas são necessárias para cada jogo.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>São usadas 52 cartas de baralho, excluindo os coringas.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Um ás conta como 1 ou 11. A mão', UNDEF(0x0), INT(10), UNDEF(0x0), 'com o valor mais próximo de 21 vencerá.', UNDEF(0x0), INT(10), UNDEF(0x0), '(Se o valor for maior que 21, a mão será', UNDEF(0x0), INT(10), UNDEF(0x0), 'estourada.)', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Uma mão de duas cartas que somam 21 é um blackjack.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Esta mão é ainda mais forte do que ter três ou mais', UNDEF(0x0), INT(10), UNDEF(0x0), 'cartas que totalizam 21.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Uma mão de sete cartas que é montada', UNDEF(0x0), INT(10), UNDEF(0x0), 'sem estourar é uma mão de sete cartas.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Isso supera todas as outras mãos, incluindo o blackjack.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Primeiro, o jogador e o dealer recebem duas cartas', UNDEF(0x0), INT(10), UNDEF(0x0), "cada, e o jogo começa com a vez do jogador.", UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Para adicionar outra carta, escolha PEDIR.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Para continuar com a mão atual, escolha PARAR.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Se as cartas do dealer somarem 16 ou menos, ele", UNDEF(0x0), INT(10), UNDEF(0x0), 'escolherá PEDIR.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Se somarem 17 ou mais, ele escolherá PARAR.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Se o jogador vencer, ele pode sair com o prêmio', UNDEF(0x0), INT(10), UNDEF(0x0), 'em dinheiro ou pode continuar jogando.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Quanto mais estrelas de vitória receber, maior será a', UNDEF(0x0), INT(10), UNDEF(0x0), 'recompensa.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Obtenha cinco estrelas para ganhar o prêmio máximo.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions BlackJack_Help

    Command("Cmd_text_08", [INT(65535), '<C1>Guia de Blackjack', INT(22)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    Command("Cmd_text_08", [INT(65535), '<C1>O jogador joga contra o dealer um a um.', INT(10), 'Cinco fichas são necessárias para cada jogo.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>São usadas 52 cartas de baralho, excluindo os coringas.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Um ás conta como 1 ou 11. A mão', INT(10), 'com o valor mais próximo de 21 vencerá.', INT(10), '(Se o valor for maior que 21, a mão será', INT(10), 'estourada.)', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Uma mão de duas cartas que somam 21 é um blackjack.', INT(10), 'Esta mão é ainda mais forte do que ter três ou mais', INT(10), 'cartas que totalizam 21.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Uma mão de sete cartas que é montada', INT(10), 'sem estourar é uma mão de sete cartas.', INT(10), 'Isso supera todas as outras mãos, incluindo o blackjack.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Primeiro, o jogador e o dealer recebem duas cartas', INT(10), "cada, e o jogo começa com a vez do jogador.", INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Para adicionar outra carta, escolha PEDIR.', INT(10), 'Para continuar com a mão atual, escolha PARAR.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), "<C1>Se as cartas do dealer somarem 16 ou menos, ele", INT(10), 'escolherá PEDIR.', INT(10), 'Se somarem 17 ou mais, ele escolherá PARAR.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Se o jogador vencer, ele pode sair com o prêmio', INT(10), 'em dinheiro ou pode continuar jogando.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Quanto mais estrelas de vitória receber, maior será a', INT(10), 'recompensa.', INT(10), 'Obtenha cinco estrelas para ganhar o prêmio máximo.', INT(22)])
    CallFunction("wait_prompt", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()