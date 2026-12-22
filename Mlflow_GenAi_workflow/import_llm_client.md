1. import OpenAi library from openai 
2. initialize an OpenAI client: 
   ---> client = OpenAI(arg1, arg2)
   ---> It's the object that carries the requests to the server and brings back the awnser (waiter that gets the food from the kitchen(server) and gives it to the people(user))

  ---> This line alone does not send anything yet. It only hires the waiter

  The waiter actually goes to to the server only when I place an order like : client.chat_completions.create(...) 