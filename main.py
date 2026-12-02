from entmaker import get_events, get_ai_response, send_message, ChatMessage, parameters, info


# Add name and prompt instructions to prompt
prompt_lines = [
  f'Your name is {info.character_name}.',
  parameters['prompt_instructions'],
]

# Add events to prompt
events = get_events(None, 30)
for event in events:
  if isinstance(event, ChatMessage):
    prompt_lines.append(f'{event.sender.name}: {event.content}')

# Print prompt to help with debugging
for line in prompt_lines:
  print(line)

# Get AI response and send to chat
prompt = '\n'.join(prompt_lines)
messages = [{'role': 'developer', 'content': prompt}]
response = get_ai_response(messages, 'gpt-4o-mini')
send_message(response)
