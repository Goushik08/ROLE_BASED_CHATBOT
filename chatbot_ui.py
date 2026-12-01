"""Jupyter (ipywidgets) chat interface for RoleBasedChatBot."""
import html
import ipywidgets as widgets
from IPython.display import display
from role_chatbot import RoleBasedChatBot

PRESET_ROLES = ["Python programming tutor", "Doctor", "Chef", "Travel guide",
                "Fitness coach", "Legal advisor", "Math teacher", "Career coach"]


def launch():
    api_key_box = widgets.Password(description="API Key:", placeholder="sk-...",
                                   layout=widgets.Layout(width="420px"))
    connect_btn = widgets.Button(description="Connect", button_style="info")
    status = widgets.HTML("<span style='color:#c0392b'>● Not connected</span>")
    role_box = widgets.Combobox(options=PRESET_ROLES, value="Python programming tutor",
                                description="Role:", ensure_option=False,
                                layout=widgets.Layout(width="420px"))
    set_role_btn = widgets.Button(description="Set Role", button_style="success")
    clear_btn = widgets.Button(description="Clear Chat", button_style="warning")
    chat_display = widgets.HTML()
    msg_input = widgets.Text(placeholder="Type your message and press Enter...",
                             continuous_update=False, layout=widgets.Layout(width="80%"))
    send_btn = widgets.Button(description="Send", button_style="primary",
                              layout=widgets.Layout(width="18%"))

    state = {"bot": None}
    messages = []  # (sender, text, kind)

    def bubble(sender, text, kind):
        text = html.escape(text).replace("\n", "<br>")
        if kind == "user":
            style = "background:#0b84ff;color:#fff;margin-left:20%;text-align:right;"
        elif kind == "bot":
            style = "background:#e9e9eb;color:#000;margin-right:20%;"
        else:
            style = "background:#fff3cd;color:#664d03;text-align:center;font-size:12px;"
        return (f"<div style='{style}padding:8px 12px;border-radius:12px;margin:4px 0;'>"
                f"<b style='font-size:11px;opacity:.7'>{html.escape(sender)}</b><br>{text}</div>")

    def render():
        # column-reverse keeps the newest message visible at the bottom
        body = "".join(bubble(*m) for m in reversed(messages))
        chat_display.value = ("<div style='height:380px;overflow-y:auto;display:flex;"
                              "flex-direction:column-reverse;border:1px solid #ccc;"
                              f"padding:10px;border-radius:8px;'>{body}</div>")

    def add(sender, text, kind):
        messages.append((sender, text, kind))
        render()

    def on_connect(_):
        key = api_key_box.value.strip()
        if not key:
            status.value = "<span style='color:#c0392b'>● Please enter an API key</span>"
            return
        try:
            new_bot = RoleBasedChatBot(api_key=key, role=role_box.value.strip() or "assistant")
            new_bot.client.models.list()  # validates the key
            state["bot"] = new_bot
            api_key_box.value = ""  # wipe key from the UI
            status.value = "<span style='color:#27ae60'>● Connected</span>"
            messages.clear()
            add("System", f"Connected. Role: {new_bot.role}", "system")
        except Exception as e:
            status.value = f"<span style='color:#c0392b'>● Failed: {html.escape(str(e))}</span>"

    def on_set_role(_):
        bot = state["bot"]
        if bot is None:
            add("System", "Connect with your API key first.", "system"); return
        new_role = role_box.value.strip()
        if not new_role:
            add("System", "Please enter a role.", "system"); return
        bot.set_role(new_role)
        messages.clear()
        add("System", f"Role changed to: {new_role}. Conversation reset.", "system")

    def on_clear(_):
        bot = state["bot"]
        if bot is None:
            return
        bot.reset()
        messages.clear()
        add("System", f"Chat cleared. Role: {bot.role}", "system")

    def on_send(_):
        bot = state["bot"]
        if bot is None:
            add("System", "Connect with your API key first.", "system"); return
        text = msg_input.value.strip()
        if not text:
            return
        msg_input.value = ""
        add("You", text, "user")
        send_btn.disabled = True
        add(bot.role, "Typing...", "bot")
        reply = bot.chat(text)
        messages.pop()  # remove "Typing..."
        add(bot.role, reply, "bot")
        send_btn.disabled = False

    connect_btn.on_click(on_connect)
    set_role_btn.on_click(on_set_role)
    clear_btn.on_click(on_clear)
    send_btn.on_click(on_send)
    msg_input.observe(lambda c: on_send(None) if c["new"] else None, names="value")

    display(widgets.VBox([
        widgets.HTML("<h3>🤖 Role-Based Chatbot</h3>"),
        widgets.HBox([api_key_box, connect_btn, status]),
        widgets.HBox([role_box, set_role_btn, clear_btn]),
        chat_display,
        widgets.HBox([msg_input, send_btn]),
    ], layout=widgets.Layout(width="760px")))
