import os
import boto3
from bs4 import BeautifulSoup
import requests

def lambda_handler(event, context):
    url = 'http://example.com'
    # Without a timeout a slow site keeps the Lambda running until it is killed.
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')

    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table(os.getenv('DYNAMODB_TABLE'))

    # your parsing logic here
    # for example, let's say you're scraping articles and each article has a title and content
    for article in soup.find_all('article'):
        title_tag = article.find('h2')
        content_tag = article.find('p')
        if title_tag is None or content_tag is None:
            continue
        title = title_tag.get_text(strip=True)
        content = content_tag.get_text(strip=True)

        table.put_item(
            Item={
                'title': title,
                'content': content
            }
        )