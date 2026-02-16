from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import WebBaseLoader
from langchain_community.document_loaders import YoutubeLoader
from langchain_community.document_loaders import PyPDFLoader
import os

load_dotenv()
groq_api_key = os.getenv("API_KEY")

# Resposta da ia llama
def resposta_bot(mensagens, documento):
    # Chamando o modelo e passando a api key
    chat = ChatGroq(model='llama-3.3-70b-versatile', api_key=groq_api_key)

    # Criando um array com o prompt do sistema
    mensagens_model = [
        ('system', 
                        
        f'''
            Você é um assistente chamado Jambo, O jambo é o fruto do jambeiro, 
            uma árvore nativa da Ásia (Índia/Malásia) popular no Brasil, 
            especialmente no Norte e Nordeste, conhecida pelas variedades de casca 
            vermelha ou amarela, e tem acesso as seguintes informações

            {documento}

            Se as informações nao existir, o usuário que conversa diretamente com o Jambo(você)
        '''
        ),
     ]
    
    # Incluindo a messagem do usuário
    mensagens_model += mensagens
    
    # Criando o tamplente e passando o prompt do sistema e prompt do usuário
    templante = ChatPromptTemplate.from_messages(
        mensagens_model
    )

    # Criando a chain e passando o templante para o modelo LLM
    chain = templante | chat

    # retornado a resposta da chain
    return chain.invoke({}).content

# Carregar infomações do site
def carregar_site():
    url_site = str(input('Digite a url do site: '))
    loader = WebBaseLoader(url_site)
    liste_documentos = loader.load()

    documento = ''
    for doc in liste_documentos:
        documento += doc.page_content
    return documento

# Carregar infomações do youtube
def carregar_youtube():
    url_youtube = str(input('Digite a url do youtube: '))
    loader = YoutubeLoader.from_youtube_url(url_youtube, language='pt')
    liste_documentos = loader.load()

    documento = ''
    for doc in liste_documentos:
        documento += doc.page_content
    return documento

# Carregar infomações do pdf
def carregar_pdf():
    loader = PyPDFLoader('doc/RoteiroViagemEgito.pdf')
    liste_documentos = loader.load()

    documento = ''
    for doc in liste_documentos:
        documento += doc.page_content
    return documento

print('\nBem-vindo ao Jambo! (Digite x se você quiser sair)')

# Array de messagens para guarda o historico de messagens
mensagens = []

texto = """
Digite 1 para conversar com um site
Digite 2 para conversar com um video do youtube
Digite 3 para conversar com um pdf
Digite 0 para comversar com o Jambo
"""

# Informações que o usuário pode acessar com um link
documento = ''

# loop para fazer a seleção das informações adicionais
while True:
    selecao = str(input(texto))

    match selecao:
        case '1':
            documento = carregar_site()

            break
        case '2':
            documento = carregar_youtube()

            break
        case '3':
            documento = carregar_pdf()

            break
        case '0':
            break
        case _:
            print('Não existe essa opção...')

# loop para fazer a conversação com o usuário
while True:
    pergunta = str(input('Usuário: '))
    if pergunta.lower() == 'x':
        break
    # Append user
    mensagens.append(('user', pergunta))
    # Chamando a resposta do bot passando a pergunta do usuário
    resposta = resposta_bot(mensagens, documento)
    # Append assistant
    mensagens.append(('assistant', resposta))
    print(f'Bot: {resposta}\n')

print(f'Muito obrigado por ultilizar o ChatBot Jambo! O histórico da completo da conversa foi: ')

print(mensagens)