import requests
import sys
from PySide6.QtWidgets import QApplication, QMessageBox, QLineEdit, QPushButton
from PySide6.QtUiTools import QUiLoader

def limpacampos():
    caixaTextoCEP.clear()
    caixaTextoRua.clear()
    caixaTextoBairro.clear()
    caixaTextoCidade.clear()
    caixaTextoUF.clear()
    caixaTextoCEP.setFocus()

def validaCampo():
    codigoCEP = caixaTextoCEP.text()
    if not codigoCEP or len(codigoCEP.replace('-', '')) != 8:
        QMessageBox.critical(telaCadastro, "Atenção", "CEP precisa ser informado corretamente.")
        caixaTextoCEP.setFocus()
    else:
        tratarCEP(codigoCEP)

def tratarCEP(codigoCEP):
    url = f"https://viacep.com.br/ws/{codigoCEP}/json/"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            dados = response.json()
            if dados.get("erro"):
                QMessageBox.critical(telaCadastro, "Erro", "CEP não encontrado na base de dados.")
            else:
                caixaTextoRua.setText(dados.get('logradouro', ''))
                caixaTextoBairro.setText(dados.get('bairro', ''))
                caixaTextoCidade.setText(dados.get('localidade', ''))
                caixaTextoUF.setText(dados.get('uf', ''))
                QMessageBox.information(telaCadastro, "Consulta CEP", "Endereço encontrado com sucesso!")
        else:
            QMessageBox.critical(telaCadastro, "Erro de Conexão", f"Erro na requisição. Código: {response.status_code}")
    except requests.exceptions.RequestException as e:
        QMessageBox.critical(telaCadastro, "Erro de Rede", f"Não foi possível conectar à API: {e}")
    except Exception as e:
        QMessageBox.critical(telaCadastro, "Erro Inesperado", f"Ocorreu uma exceção: {str(e)}")



app = QApplication(sys.argv)

# Carrega a interface a partir do arquivo .ui

loader = QUiLoader()
telaCadastro = loader.load("aqui você coloca o nome do arquivo da tela que você criou no designer") 

# Encontra cada componente pelo 'objectName' que foi definido no Designer
# e os torna acessíveis para as suas funções
caixaTextoCEP = telaCadastro.findChild(QLineEdit, "caixaTextoCEP")
caixaTextoRua = telaCadastro.findChild(QLineEdit, "caixaTextoRua")
caixaTextoBairro = telaCadastro.findChild(QLineEdit, "caixaTextoBairro")
caixaTextoCidade = telaCadastro.findChild(QLineEdit, "caixaTextoCidade")
caixaTextoUF = telaCadastro.findChild(QLineEdit, "caixaTextoUF")
botaoBuscarCEP = telaCadastro.findChild(QPushButton, "botaoBuscarCEP")
botaoLimpar = telaCadastro.findChild(QPushButton, "botaoLimpar")

# Desabilita os campos que não devem ser editados pelo usuário
caixaTextoRua.setEnabled(False)
caixaTextoBairro.setEnabled(False)
caixaTextoCidade.setEnabled(False)
caixaTextoUF.setEnabled(False)

# Conecta os botões da sua interface às suas funções
botaoBuscarCEP.clicked.connect(validaCampo)
botaoLimpar.clicked.connect(limpacampos)

# Mostra a tela e inicia a aplicação
telaCadastro.show()
sys.exit(app.exec()) # No PySide6, o comando é exec() sem o underline
