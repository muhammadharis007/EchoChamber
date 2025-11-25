import os
import random
from agents import Agent

class SimulationOrchestrator:
    def __init__(self, config_data, api_keys):
        self.history = []
        self.agents = {}
        self.active_scenario = "default"
        
        # Load Probability Constants
        mods = config_data.get('probability_modifiers', {})
        self.SILENCE_WEIGHT = mods.get('silence_weight_factor', 0.02)
        self.MENTION_BUMP = mods.get('mention_bump', 0.1)
        self.TAG_BUFF = mods.get('tag_buff_weight', 30.0)
        self.LAST_SPEAKER_DEBUFF = mods.get('last_speaker_debuff', 0.6)
        
        self.global_context = ""
        context_path = config_data.get('global_context_path')
        
        if context_path and os.path.exists(context_path):
            try:
                with open(context_path, 'r', encoding='utf-8') as f:
                    self.global_context = f.read()
                print(f"Loaded global context: {len(self.global_context)} chars")
            except Exception as e:
                print(f"Error loading global context: {e}")

        # Initialize Agents
        for agent_cfg in config_data['agents']:
            a_id = agent_cfg['id']
            self.agents[a_id] = Agent(
                id=a_id,
                name=agent_cfg['name'],
                api_key=api_keys.get(a_id),
                system_prompt=agent_cfg['prompt'],
                pfp_path=agent_cfg['pfp']
            )
            # Set base frequency
            self.agents[a_id].base_freq = agent_cfg.get('frequency', 0.1)

    def select_next_speaker(self, last_message):
        """Your Custom Weighted Algorithm"""
        last_speaker_name = last_message.split(":")[0] if ":" in last_message else ""
        
        # 1. Identify valid candidates
        candidates = list(self.agents.values())
        weights = {}

        for agent in candidates:
            # Base weight
            w = agent.base_freq
            
            # Modifier: Silence (Feed the quiet ones)
            w += (self.SILENCE_WEIGHT * agent.turns_since_spoken)
            
            # Modifier: Mention Heat (If someone said 'Haris', Haris wants to talk)
            if agent.name in last_message and f"@{agent.name}" not in last_message:
                agent.mention_heat += 1
                w += (self.MENTION_BUMP * agent.mention_heat)
            
            # Modifier: Direct Tag (The "Summoning" buff)
            if agent.tag_buff > 0:
                w += self.TAG_BUFF
                agent.tag_buff -= 1 # Consume the buff
            
            # Modifier: Last Speaker Debuff (Prevent monologues)
            if agent.name == last_speaker_name:
                w *= self.LAST_SPEAKER_DEBUFF
                
            weights[agent] = w

        # 2. Normalize and Select
        total_weight = sum(weights.values())
        if total_weight == 0:
            chosen_agent = random.choice(candidates)
        else:
            normalized = [w/total_weight for w in weights.values()]
            chosen_agent = random.choices(candidates, weights=normalized, k=1)[0]
        
        # 3. Update States
        for agent in candidates:
            if agent == chosen_agent:
                agent.turns_since_spoken = 0
                agent.mention_heat = 0 # Reset heat on speak
            else:
                agent.turns_since_spoken += 1
                
        return chosen_agent

    def process_turn(self):
        """Runs one turn of the simulation"""
        if not self.history:
            return None # Waiting for start

        last_msg = self.history[-1]
        speaker = self.select_next_speaker(last_msg)
        
        # Generate Text
        reply_text = speaker.generate_reply(self.history, self.global_context)
        
        # Check for tags in the new message (e.g. "@Ali")
        for agent in self.agents.values():
            if f"@{agent.name}" in reply_text:
                agent.tag_buff = 3 # Give them high priority for next 3 turns
        
        full_msg = f"{speaker.name}: {reply_text}"
        self.history.append(full_msg)
        
        return {
            "sender": speaker.name,
            "text": reply_text,
            "pfp": speaker.pfp
        }

    def start(self, scenario_prompt):
        self.history = [f"System: {scenario_prompt}"]
        for agent in self.agents.values():
            agent.reset_state()