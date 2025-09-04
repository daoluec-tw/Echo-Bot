from flask import Flask, request, abort
from linebot.v3 import (
    WebhookHandler
)
from linebot.v3.exceptions import (
    InvalidSignatureError
)
from linebot.v3.messaging import (
    Configuration,
    ApiClient,
    MessagingApi,
    ReplyMessageRequest,
    TextMessage,
    QuickReply,  # 導入 QuickReply
    QuickReplyItem,  # 導入 QuickReplyItem
    PostbackAction # 導入 PostbackAction
)
from linebot.v3.webhooks import (
    MessageEvent,
    TextMessageContent,
    PostbackEvent
)
import os
app = Flask(__name__)

# 你的 Token 和 Secret
configuration = Configuration(access_token=('JVom1wFeOwJncNuSSdEyiCupS+KUwV2Dgxatoqz9U7oSWY2xOqN8DUVYWrX5UuudpisvcDH6ozLcxXDtH4fgLNXxeyoV+1jhd5rSm4j1mJINiBVCUOpDDfqDYo/jCLPhl++/AfoNBwr9VNqiOV6iHAdB04t89/1O/w1cDnyilFU='))
line_handler = WebhookHandler(('f9062cb3994c4d062e422150f2961e53'))


@app.route("/callback", methods=['POST'])
def callback():
    # get X-Line-Signature header value
    signature = request.headers['X-Line-Signature']

    # get request body as text
    body = request.get_data(as_text=True)
    app.logger.info("Request body: " + body)

    # handle webhook body
    try:
        line_handler.handle(body, signature)
    except InvalidSignatureError:
        app.logger.info("Invalid signature. Please check your channel access token/channel secret.")
        abort(400)

    return 'OK'

@line_handler.add(MessageEvent, message=TextMessageContent)
def handle_message(event):
    with ApiClient(configuration) as api_client:
        line_bot_api = MessagingApi(api_client)
                # 取得使用者傳送的訊息內容
        user_message = event.message.text
        if user_message == "提問":
        # 建立快速回覆按鈕
            quick_reply_items = [
                QuickReplyItem(action=PostbackAction(label="同風里", data="action=A")),
                QuickReplyItem(action=PostbackAction(label="文昌里", data="action=B")),
                QuickReplyItem(action=PostbackAction(label="新店里", data="action=C")),
                QuickReplyItem(action=PostbackAction(label="明德里", data="action=D"))
            ]
        
            quick_reply_object = QuickReply(items=quick_reply_items)

            # 回覆訊息並加入快速回覆物件
            line_bot_api.reply_message_with_http_info(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[TextMessage(text="請問您所在里：", quick_reply=quick_reply_object)]
            )
            )
        else:
            # 如果不是，則傳送一個預設回覆，或是你可以選擇不回覆
            line_bot_api.reply_message_with_http_info(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[TextMessage(text="您好，將由專人為您回覆")]              
            )
            )
        if user_message == "新店里" or user_message == "文昌里" or user_message == "明德里":
        # 建立快速回覆按鈕
            quick_reply_items = [
                QuickReplyItem(action=PostbackAction(label="孝三路(忠一路~忠四路區段)", data="action=D")),
                QuickReplyItem(action=PostbackAction(label="忠二路(孝一路~孝四路區段)", data="action=E")),
            ]
        
            quick_reply_object = QuickReply(items=quick_reply_items)

            # 回覆訊息並加入快速回覆物件
            line_bot_api.reply_message_with_http_info(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[TextMessage(text="請問您所在里：", quick_reply=quick_reply_object)]
            )
            )
        else:
            # 如果不是，則傳送一個預設回覆，或是你可以選擇不回覆
            line_bot_api.reply_message_with_http_info(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[TextMessage(text="您好，將由專人為您回覆")]              
            )
            )
@line_handler.add(PostbackEvent)
def handle_postback(event):
    with ApiClient(configuration) as api_client:
        line_bot_api = MessagingApi(api_client)

        # 3. 取得按鈕傳回的 data
        postback_data = event.postback.data
        
        # 4. 判斷 data 的內容並回覆
        if postback_data == "action=A":
            reply_text = "同風里"
        elif postback_data == "action=B":
            reply_text = "文昌里"
        elif postback_data == "action=C":
            reply_text = "新店里"
        elif postback_data == "action=D":
            reply_text = "孝三路(忠一路~忠四路區段)"
        elif postback_data == "action=E":
            reply_text = "忠二路(孝一路~孝四路區段)"    
        else:
            reply_text = "稍後將由專人為您服務" # 預設的回覆

        line_bot_api.reply_message(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[TextMessage(text=reply_text)]
            )
        )
        

if __name__ == "__main__":

    app.run()
