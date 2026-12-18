# Current Plan
1. User sends message to bot via Telegram
2. Bot receives the message content
3. Handler passes the message to the parser
4. Parser parses the message to determine the type of expense and amount
5. Handler passes the type and amount to the appropriate api_client function
6. The api_client function returns the result
7. Handler replies to user with the result, or an error message if the parse or API call failed