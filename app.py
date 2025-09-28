from flask import Flask, jsonify
from ebaysdk.finding import Connection as Finding
import json
import datetime

app = Flask(__name__)

EBAY_APP_ID = "kaoritsu-ebagas-PRD-9512bffba-ac1de83b"  # AppID

@app.route('/scrape', methods=['GET'])
def scrape_rivals():
    api = Finding(appid=EBAY_APP_ID, config_file=None, siteid="EBAY-US")
    response = api.execute('findItemsAdvanced', {
        'keywords': 'seller:ask japan',  # テストセラー
        'sortOrder': 'StartTimeNewest',
        'paginationInput': {'entriesPerPage': 10}
    })
    items = [{"title": item.title, "price": item.sellingStatus.currentPrice.value, "url": item.viewItemURL}
             for item in response.reply.searchResult.item]
    return jsonify({"status": "success", "items": items}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)