from flask import Flask, jsonify, request  # requestを追加
from ebaysdk.finding import Connection as Finding
import json
import datetime

app = Flask(__name__)

EBAY_APP_ID = "kaoritsu-ebagas-PRD-9512bffba-ac1de83b"  # AppID

@app.route('/scrape', methods=['GET'])
def scrape_rivals():  # 関数名をルートに合わせる
    api = Finding(appid=EBAY_APP_ID, config_file=None, siteid="EBAY-US")
    response = api.execute('findItemsAdvanced', {
        'keywords': 'seller:ask japan',  # テストセラー
        'sortOrder': 'StartTimeNewest',
        'paginationInput': {'entriesPerPage': 10}
    })
    items = [{"title": item.title, "price": item.sellingStatus.currentPrice.value, "url": item.viewItemURL}
             for item in response.reply.searchResult.item]
    return jsonify({"status": "success", "items": items}), 200

@app.route('/ebay/notifications', methods=['GET', 'POST'])
def handle_notifications():
    if request.method == 'GET':
        # 検証トークンを返す
        token = request.args.get('token')
        if token:
            return token, 200
        return 'No token provided', 400
    elif request.method == 'POST':
        # 通知を処理（仮実装）
        data = request.get_data()
        print(f"Received notification: {data}")
        return 'OK', 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)