// JavaScript personalizado para o Sistema de Coleção de Jogos

// Função para confirmar exclusão
function confirmarExclusao(mensagem = 'Tem certeza que deseja excluir este item?') {
    return confirm(mensagem);
}

// Função para mostrar mensagens temporárias
function mostrarMensagem(tipo, mensagem, duracao = 3000) {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${tipo} alert-dismissible fade show position-fixed`;
    alertDiv.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
    alertDiv.innerHTML = `
        ${mensagem}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;

    document.body.appendChild(alertDiv);

    // Remover automaticamente após a duração
    setTimeout(() => {
        if (alertDiv.parentNode) {
            alertDiv.remove();
        }
    }, duracao);
}

// Função para validar formulários
function validarFormulario(form) {
    const campos = form.querySelectorAll('input[required], select[required], textarea[required]');
    let valido = true;

    campos.forEach(campo => {
        if (!campo.value.trim()) {
            campo.classList.add('is-invalid');
            valido = false;
        } else {
            campo.classList.remove('is-invalid');
            campo.classList.add('is-valid');
        }
    });

    return valido;
}

// Inicializar quando o DOM estiver carregado
document.addEventListener('DOMContentLoaded', function() {
    // Adicionar classe fade-in aos elementos principais
    const containers = document.querySelectorAll('.container');
    containers.forEach(container => {
        container.classList.add('fade-in');
    });

    // Validar formulários antes do submit
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!validarFormulario(form)) {
                e.preventDefault();
                mostrarMensagem('danger', 'Por favor, preencha todos os campos obrigatórios.');
            }
        });
    });

    // Melhorar botões de exclusão
    const botoesDelete = document.querySelectorAll('a[href*="deletar"], button[type="submit"][formaction*="deletar"]');
    botoesDelete.forEach(botao => {
        botao.addEventListener('click', function(e) {
            if (!confirmarExclusao()) {
                e.preventDefault();
            }
        });
    });
});

// Função para preview de imagens (futuro)
function previewImagem(input, previewId) {
    if (input.files && input.files[0]) {
        const reader = new FileReader();
        reader.onload = function(e) {
            document.getElementById(previewId).src = e.target.result;
        };
        reader.readAsDataURL(input.files[0]);
    }
}