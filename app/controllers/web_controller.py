from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter(tags=["Web"])

CHAT_PAGE_HTML = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Chatbot RAG IA</title>
    <style>
        :root {
            --bg: #f6f8fb;
            --panel: #ffffff;
            --panel-soft: #eef6f3;
            --text: #17202a;
            --muted: #637083;
            --line: #d9e1ea;
            --primary: #087f6f;
            --primary-dark: #056255;
            --accent: #c65d3a;
            --bot: #ffffff;
            --user: #087f6f;
            --shadow: 0 18px 45px rgba(23, 32, 42, 0.12);
            --radius: 8px;
            font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }

        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            min-height: 100svh;
            background: var(--bg);
            color: var(--text);
        }

        button,
        textarea {
            font: inherit;
        }

        .page {
            min-height: 100svh;
            display: grid;
            grid-template-rows: auto 1fr auto;
        }

        .topbar {
            border-bottom: 1px solid var(--line);
            background: rgba(255, 255, 255, 0.94);
        }

        .topbar-inner {
            width: min(1120px, calc(100% - 32px));
            min-height: 72px;
            margin: 0 auto;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 18px;
        }

        .brand {
            display: flex;
            align-items: center;
            gap: 12px;
            min-width: 0;
        }

        .brand-mark {
            width: 44px;
            height: 44px;
            display: grid;
            place-items: center;
            flex: 0 0 auto;
            border-radius: 8px;
            background: var(--primary);
            color: #ffffff;
            font-weight: 800;
            line-height: 1;
            box-shadow: 0 10px 20px rgba(8, 127, 111, 0.22);
        }

        .brand-title {
            margin: 0;
            font-size: 1.04rem;
            font-weight: 760;
        }

        .brand-subtitle {
            margin: 3px 0 0;
            color: var(--muted);
            font-size: 0.88rem;
        }

        .status-pill {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            min-height: 36px;
            padding: 0 12px;
            border: 1px solid var(--line);
            border-radius: 999px;
            color: var(--muted);
            background: #ffffff;
            font-size: 0.86rem;
            white-space: nowrap;
        }

        .status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #23a36d;
        }

        .main {
            width: min(1120px, calc(100% - 32px));
            margin: 28px auto;
            display: grid;
            grid-template-columns: minmax(0, 1fr) 320px;
            gap: 20px;
            min-height: 0;
        }

        .chat-shell {
            min-height: 620px;
            display: grid;
            grid-template-rows: auto 1fr auto;
            overflow: hidden;
            border: 1px solid var(--line);
            border-radius: var(--radius);
            background: var(--panel);
            box-shadow: var(--shadow);
        }

        .chat-header {
            min-height: 72px;
            padding: 16px 18px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
            border-bottom: 1px solid var(--line);
            background: var(--panel);
        }

        .chat-header h2 {
            margin: 0;
            font-size: 1rem;
        }

        .chat-header p {
            margin: 4px 0 0;
            color: var(--muted);
            font-size: 0.88rem;
        }

        .clear-button {
            min-height: 38px;
            border: 1px solid var(--line);
            border-radius: 8px;
            background: #ffffff;
            color: var(--text);
            cursor: pointer;
            padding: 0 12px;
        }

        .clear-button:hover {
            border-color: var(--primary);
        }

        .chat-actions {
            display: flex;
            align-items: center;
            gap: 8px;
            flex: 0 0 auto;
        }

        .upload-button {
            min-height: 38px;
            border: 1px solid var(--primary);
            border-radius: 8px;
            background: var(--primary);
            color: #ffffff;
            cursor: pointer;
            padding: 0 12px;
            font-weight: 700;
        }

        .upload-button:hover {
            background: var(--primary-dark);
            border-color: var(--primary-dark);
        }

        .upload-button:disabled {
            cursor: not-allowed;
            border-color: #aab7c4;
            background: #aab7c4;
        }

        .file-input {
            display: none;
        }

        .messages {
            min-height: 0;
            overflow-y: auto;
            padding: 20px;
            background:
                linear-gradient(#ffffff 30%, rgba(255, 255, 255, 0)),
                linear-gradient(rgba(255, 255, 255, 0), #ffffff 70%),
                var(--panel);
            background-attachment: local, local, scroll;
        }

        .message-row {
            display: flex;
            gap: 10px;
            margin-bottom: 16px;
        }

        .message-row.user {
            justify-content: flex-end;
        }

        .avatar {
            width: 34px;
            height: 34px;
            display: grid;
            place-items: center;
            flex: 0 0 auto;
            border-radius: 8px;
            background: var(--panel-soft);
            color: var(--primary-dark);
            font-size: 0.78rem;
            font-weight: 800;
        }

        .user .avatar {
            order: 2;
            background: #fff1eb;
            color: var(--accent);
        }

        .bubble {
            max-width: min(74%, 720px);
            padding: 12px 14px;
            border-radius: 8px;
            border: 1px solid var(--line);
            background: var(--bot);
            color: var(--text);
            line-height: 1.5;
            overflow-wrap: anywhere;
        }

        .user .bubble {
            border-color: var(--primary);
            background: var(--user);
            color: #ffffff;
        }

        .bubble-meta {
            margin-top: 6px;
            color: var(--muted);
            font-size: 0.76rem;
        }

        .user .bubble-meta {
            color: rgba(255, 255, 255, 0.78);
        }

        .composer {
            padding: 16px;
            border-top: 1px solid var(--line);
            background: #ffffff;
        }

        .composer-form {
            display: grid;
            grid-template-columns: 1fr auto;
            gap: 10px;
            align-items: end;
        }

        .input-wrap {
            border: 1px solid var(--line);
            border-radius: 8px;
            background: #ffffff;
            transition: border-color 0.18s ease, box-shadow 0.18s ease;
        }

        .input-wrap:focus-within {
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(8, 127, 111, 0.14);
        }

        textarea {
            width: 100%;
            max-height: 160px;
            min-height: 52px;
            resize: none;
            border: 0;
            outline: 0;
            padding: 14px 14px 12px;
            color: var(--text);
            background: transparent;
            line-height: 1.45;
        }

        textarea::placeholder {
            color: #8693a3;
        }

        .send-button {
            min-width: 112px;
            min-height: 52px;
            border: 0;
            border-radius: 8px;
            background: var(--primary);
            color: #ffffff;
            cursor: pointer;
            font-weight: 730;
        }

        .send-button:hover {
            background: var(--primary-dark);
        }

        .send-button:disabled {
            cursor: not-allowed;
            background: #aab7c4;
        }

        .side-panel {
            align-self: start;
            border: 1px solid var(--line);
            border-radius: var(--radius);
            background: var(--panel);
            box-shadow: 0 12px 34px rgba(23, 32, 42, 0.08);
            overflow: hidden;
        }

        .side-section {
            padding: 18px;
            border-bottom: 1px solid var(--line);
        }

        .side-section:last-child {
            border-bottom: 0;
        }

        .side-section h3 {
            margin: 0 0 10px;
            font-size: 0.95rem;
        }

        .side-section p,
        .side-section li {
            color: var(--muted);
            font-size: 0.9rem;
            line-height: 1.45;
        }

        .side-section p {
            margin: 0;
        }

        .side-section ul {
            margin: 0;
            padding-left: 18px;
        }

        .typing {
            display: inline-flex;
            align-items: center;
            gap: 5px;
        }

        .typing span {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: var(--muted);
            animation: pulse 1s infinite ease-in-out;
        }

        .typing span:nth-child(2) {
            animation-delay: 0.15s;
        }

        .typing span:nth-child(3) {
            animation-delay: 0.3s;
        }

        .footer {
            padding: 16px;
            text-align: center;
            color: var(--muted);
            font-size: 0.84rem;
        }

        .sr-only {
            position: absolute;
            width: 1px;
            height: 1px;
            padding: 0;
            margin: -1px;
            overflow: hidden;
            clip: rect(0, 0, 0, 0);
            white-space: nowrap;
            border: 0;
        }

        @keyframes pulse {
            0%, 80%, 100% {
                opacity: 0.35;
                transform: translateY(0);
            }
            40% {
                opacity: 1;
                transform: translateY(-3px);
            }
        }

        @media (max-width: 880px) {
            .main {
                grid-template-columns: 1fr;
            }

            .side-panel {
                order: -1;
            }

            .chat-shell {
                min-height: 68svh;
            }
        }

        @media (max-width: 620px) {
            .topbar-inner,
            .main {
                width: min(100% - 20px, 1120px);
            }

            .topbar-inner {
                min-height: 84px;
                align-items: flex-start;
                padding: 12px 0;
                flex-direction: column;
            }

            .status-pill {
                display: none;
            }

            .chat-header,
            .composer {
                padding: 14px;
            }

            .chat-header {
                align-items: flex-start;
                flex-direction: column;
            }

            .chat-actions {
                width: 100%;
            }

            .chat-actions button {
                flex: 1 1 0;
            }

            .messages {
                padding: 14px;
            }

            .bubble {
                max-width: 86%;
            }

            .composer-form {
                grid-template-columns: 1fr;
            }

            .send-button {
                width: 100%;
            }
        }
    </style>
</head>
<body>
    <div class="page">
        <header class="topbar">
            <div class="topbar-inner">
                <div class="brand" aria-label="Chatbot RAG IA">
                    <div class="brand-mark" aria-hidden="true">IA</div>
                    <div>
                        <h1 class="brand-title">Chatbot RAG IA</h1>
                        <p class="brand-subtitle">Atendimento inteligente para consultas sobre seguros</p>
                    </div>
                </div>
                <div class="status-pill" aria-live="polite">
                    <span class="status-dot" aria-hidden="true"></span>
                    <span id="connectionStatus">API conectada</span>
                </div>
            </div>
        </header>

        <main class="main">
            <section class="chat-shell" aria-label="Chat com assistente de seguros">
                <div class="chat-header">
                    <div>
                        <h2>Conversa</h2>
                        <p id="conversationStatus">Pronto para responder com base nos documentos indexados.</p>
                    </div>
                    <div class="chat-actions">
                        <input class="file-input" id="fileInput" type="file" accept="application/pdf,.pdf" />
                        <button class="upload-button" id="uploadButton" type="button">Enviar PDF</button>
                        <button class="clear-button" id="clearButton" type="button">Limpar</button>
                    </div>
                </div>

                <div class="messages" id="messages" aria-live="polite" aria-atomic="false"></div>

                <div class="composer">
                    <form class="composer-form" id="chatForm">
                        <label class="sr-only" for="messageInput">Pergunta</label>
                        <div class="input-wrap">
                            <textarea
                                id="messageInput"
                                name="message"
                                rows="1"
                                minlength="3"
                                maxlength="1200"
                                autocomplete="off"
                                placeholder="Pergunte sobre coberturas, apolices, sinistros ou assistencias..."
                                required
                            ></textarea>
                        </div>
                        <button class="send-button" id="sendButton" type="submit">Enviar</button>
                    </form>
                </div>
            </section>

            <aside class="side-panel" aria-label="Contexto do atendimento">
                <section class="side-section">
                    <h3>Base de conhecimento</h3>
                    <p>As respostas usam os documentos PDF enviados para a API de indexacao.</p>
                </section>
            </aside>
        </main>

        <footer class="footer">
            Chatbot RAG IA - Interface web para atendimento com IA
        </footer>
    </div>

    <script>
        const API_ENDPOINT = "/api/v1/chat/perguntar";
        const UPLOAD_ENDPOINT = "/api/v1/documents/upload";

        const chatForm = document.getElementById("chatForm");
        const clearButton = document.getElementById("clearButton");
        const connectionStatus = document.getElementById("connectionStatus");
        const conversationStatus = document.getElementById("conversationStatus");
        const fileInput = document.getElementById("fileInput");
        const messageInput = document.getElementById("messageInput");
        const messages = document.getElementById("messages");
        const sendButton = document.getElementById("sendButton");
        const uploadButton = document.getElementById("uploadButton");

        const welcomeMessage = "Ola. Sou o Chatbot RAG IA. Envie um PDF para indexar ou faca uma pergunta sobre os documentos de seguros ja indexados.";

        function nowTime() {
            return new Intl.DateTimeFormat("pt-BR", {
                hour: "2-digit",
                minute: "2-digit"
            }).format(new Date());
        }

        function appendMessage(role, text) {
            const row = document.createElement("div");
            row.className = `message-row ${role}`;

            const avatar = document.createElement("div");
            avatar.className = "avatar";
            avatar.setAttribute("aria-hidden", "true");
            avatar.textContent = role === "user" ? "VC" : "IA";

            const bubble = document.createElement("div");
            bubble.className = "bubble";

            const content = document.createElement("div");
            content.textContent = text;

            const meta = document.createElement("div");
            meta.className = "bubble-meta";
            meta.textContent = nowTime();

            bubble.append(content, meta);
            row.append(avatar, bubble);
            messages.appendChild(row);
            messages.scrollTop = messages.scrollHeight;

            return row;
        }

        function appendTyping() {
            const row = document.createElement("div");
            row.className = "message-row";
            row.id = "typingIndicator";
            row.innerHTML = `
                <div class="avatar" aria-hidden="true">IA</div>
                <div class="bubble" aria-label="Assistente digitando">
                    <div class="typing" aria-hidden="true">
                        <span></span><span></span><span></span>
                    </div>
                </div>
            `;
            messages.appendChild(row);
            messages.scrollTop = messages.scrollHeight;
        }

        function removeTyping() {
            const typing = document.getElementById("typingIndicator");
            if (typing) {
                typing.remove();
            }
        }

        function setLoading(isLoading) {
            sendButton.disabled = isLoading;
            messageInput.disabled = isLoading;
            uploadButton.disabled = isLoading;
            conversationStatus.textContent = isLoading
                ? "Consultando a base de conhecimento..."
                : "Pronto para responder com base nos documentos indexados.";
        }

        function setUploadLoading(isLoading) {
            uploadButton.disabled = isLoading;
            sendButton.disabled = isLoading;
            messageInput.disabled = isLoading;
            uploadButton.textContent = isLoading ? "Enviando..." : "Enviar PDF";
            conversationStatus.textContent = isLoading
                ? "Indexando documento PDF..."
                : "Pronto para responder com base nos documentos indexados.";
        }

        function resizeInput() {
            messageInput.style.height = "auto";
            messageInput.style.height = `${Math.min(messageInput.scrollHeight, 160)}px`;
        }

        async function sendMessage(question) {
            const response = await fetch(API_ENDPOINT, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ answer: question })
            });

            const payload = await response.json().catch(() => ({}));

            if (!response.ok) {
                const detail = payload.detail || "Nao foi possivel processar sua pergunta.";
                throw new Error(detail);
            }

            return payload.response || "Nao encontrei uma resposta para essa pergunta.";
        }

        async function uploadDocument(file) {
            const formData = new FormData();
            formData.append("file", file);

            const response = await fetch(UPLOAD_ENDPOINT, {
                method: "POST",
                body: formData
            });

            const payload = await response.json().catch(() => ({}));

            if (!response.ok) {
                const detail = payload.detail || "Nao foi possivel indexar o documento.";
                throw new Error(detail);
            }

            return payload;
        }

        chatForm.addEventListener("submit", async (event) => {
            event.preventDefault();

            const question = messageInput.value.trim();
            if (question.length < 3) {
                conversationStatus.textContent = "Digite uma pergunta com pelo menos 3 caracteres.";
                messageInput.focus();
                return;
            }

            appendMessage("user", question);
            messageInput.value = "";
            resizeInput();
            setLoading(true);
            appendTyping();

            try {
                const answer = await sendMessage(question);
                removeTyping();
                appendMessage("bot", answer);
                connectionStatus.textContent = "API conectada";
            } catch (error) {
                removeTyping();
                appendMessage("bot", `Erro: ${error.message}`);
                connectionStatus.textContent = "Falha na API";
            } finally {
                setLoading(false);
                messageInput.focus();
            }
        });

        messageInput.addEventListener("input", resizeInput);

        uploadButton.addEventListener("click", () => {
            fileInput.click();
        });

        fileInput.addEventListener("change", async () => {
            const file = fileInput.files[0];
            fileInput.value = "";

            if (!file) {
                return;
            }

            const isPdf = file.type === "application/pdf" || file.name.toLowerCase().endsWith(".pdf");
            if (!isPdf) {
                appendMessage("bot", "Envie apenas arquivos PDF para indexacao.");
                return;
            }

            appendMessage("user", `Indexar documento: ${file.name}`);
            setUploadLoading(true);
            appendTyping();

            try {
                const result = await uploadDocument(file);
                removeTyping();
                appendMessage("bot", `${result.message} Chunks criados: ${result.chunks_created}.`);
                connectionStatus.textContent = "API conectada";
            } catch (error) {
                removeTyping();
                appendMessage("bot", `Erro ao indexar PDF: ${error.message}`);
                connectionStatus.textContent = "Falha na API";
            } finally {
                setUploadLoading(false);
                messageInput.focus();
            }
        });

        messageInput.addEventListener("keydown", (event) => {
            if (event.key === "Enter" && !event.shiftKey) {
                event.preventDefault();
                chatForm.requestSubmit();
            }
        });

        clearButton.addEventListener("click", () => {
            messages.innerHTML = "";
            appendMessage("bot", welcomeMessage);
            messageInput.focus();
        });

        appendMessage("bot", welcomeMessage);
    </script>
</body>
</html>
"""


@router.get("/", response_class=HTMLResponse)
def home() -> HTMLResponse:
    return HTMLResponse(content=CHAT_PAGE_HTML)


@router.get("/chat", response_class=HTMLResponse)
def chat_page() -> HTMLResponse:
    return HTMLResponse(content=CHAT_PAGE_HTML)
