import discord
from discord.ext import commands
import discord.ui
from rapidfuzz import fuzz
import json
import datetime
import sqlite3
import random
from questions_and_menus import ALL_QUESTIONS, EASY_KEYS, MID_KEYS, HARD_KEYS, BOSS_KEYS, MENU_CLEAN, MENU_ACTIVE

# ==========================================
# ⚠️ FINAL SYSTEM CONFIGURATION ⚠️
# ==========================================
TOKEN =''


# --- 🗄️ DATABASE ---
DB_NAME = "ctf_data.db"
def init_db():
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute('PRAGMA journal_mode=WAL;')
    c.execute('''CREATE TABLE IF NOT EXISTS solves (user_id INTEGER, user_display_name TEXT, terminal_id TEXT, pts INTEGER, timestamp DATETIME)''')
    c.execute('''CREATE TABLE IF NOT EXISTS stats (user_id INTEGER PRIMARY KEY, user_display_name TEXT, penalties INTEGER DEFAULT 0, current_mode TEXT DEFAULT 'none', current_run_start DATETIME, grid TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS run_history (user_id INTEGER, mode TEXT, score INTEGER, time_seconds REAL, user_display_name TEXT, timestamp DATETIME)''')
    c.execute('''CREATE TABLE IF NOT EXISTS sys_config (key TEXT PRIMARY KEY, value INTEGER)''')
    c.execute('''CREATE INDEX IF NOT EXISTS idx_run_history_leaderboard ON run_history (mode, score DESC, time_seconds ASC)''')
    c.execute('''CREATE INDEX IF NOT EXISTS idx_run_history_pbs ON run_history (user_id, mode)''')
    conn.commit(); conn.close()

init_db()

user_active_terminals = {} 
verified_users = set()
last_leaderboard_hash = None
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="*", intents=intents)

# --- 🧮 HELPERS ---
def ensure_user_stats(uid, uname):
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute("INSERT OR IGNORE INTO stats (user_id, user_display_name) VALUES (?, ?)", (uid, uname))
    c.execute("UPDATE stats SET user_display_name = ? WHERE user_id = ?", (uname, uid))
    conn.commit(); conn.close()

def generate_user_mission(uid, mode="standard"):
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    
    # 1. CLEAR OLD DATA FOR THIS USER
    c.execute("DELETE FROM solves WHERE user_id = ?", (uid,))
    
    # 2. GENERATE THE NEW GRID AS A DICTIONARY
    grid = {}
    if mode == "standard":
        e_picks = random.sample(EASY_KEYS, 10)
        m_picks = random.sample(MID_KEYS, 10)
        h_picks = random.sample(HARD_KEYS, 10)
        for i, qid in enumerate(e_picks, 1): grid[str(i)] = qid
        for i, qid in enumerate(m_picks, 11): grid[str(i)] = qid
        for i, qid in enumerate(h_picks, 21): grid[str(i)] = qid
        grid["0"] = random.choice(BOSS_KEYS)
    elif mode == "easy":
        for i, qid in enumerate(random.sample(EASY_KEYS, 10), 1): grid[str(i)] = qid
    elif mode == "medium":
        for i, qid in enumerate(random.sample(MID_KEYS, 10), 1): grid[str(i)] = qid
    elif mode == "hard":
        for i, qid in enumerate(random.sample(HARD_KEYS, 10), 1): grid[str(i)] = qid
        
    # 3. CONVERT DICT TO STRING AND SAVE TO STATS
    grid_json = json.dumps(grid)
    c.execute("""
        UPDATE stats 
        SET current_mode = ?, penalties = 0, current_run_start = ?, grid = ?
        WHERE user_id = ?
    """, (mode, datetime.datetime.now().isoformat(), grid_json, uid))
    
    conn.commit(); conn.close()

def get_user_grid(uid):
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute("SELECT grid FROM stats WHERE user_id = ?", (uid,))
    res = c.fetchone(); conn.close()
    if res and res[0]:
        return json.loads(res[0]) # Converts the string back into a Python dictionary!
    return {}

def get_user_mode(uid):
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute("SELECT current_mode FROM stats WHERE user_id = ?", (uid,))
    res = c.fetchone(); conn.close()
    return res[0] if res else "none"

def get_run_start(uid):
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute("SELECT current_run_start FROM stats WHERE user_id = ?", (uid,))
    res = c.fetchone(); conn.close()
    return datetime.datetime.fromisoformat(res[0]) if res and res[0] else None

def swap_user_mission(uid, terminal_id, new_pool_q_id):
    # Fetch the grid, update the one key, and save it back
    grid = get_user_grid(uid)
    grid[terminal_id] = new_pool_q_id
    
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute("UPDATE stats SET grid = ? WHERE user_id = ?", (json.dumps(grid), uid))
    conn.commit(); conn.close()

def add_solve(uid, uname, terminal_id, pts):
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute("INSERT INTO solves (user_id, user_display_name, terminal_id, pts, timestamp) VALUES (?, ?, ?, ?, ?)", 
              (uid, uname, terminal_id, pts, datetime.datetime.now().isoformat()))
    conn.commit(); conn.close()

def add_penalty(uid, amount):
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute("UPDATE stats SET penalties = penalties + ? WHERE user_id = ?", (amount, uid))
    conn.commit(); conn.close()

def get_total_score(user_id):
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute("SELECT IFNULL(SUM(pts), 0) FROM solves WHERE user_id = ?", (user_id,))
    pts = c.fetchone()[0]
    c.execute("SELECT IFNULL(penalties, 0) FROM stats WHERE user_id = ?", (user_id,))
    pens_row = c.fetchone()
    pens = pens_row[0] if pens_row else 0
    conn.close()
    return pts - pens

def format_time(seconds):
    """Converts raw seconds into a clean 00m 00s format."""
    m, s = divmod(int(seconds), 60)
    h, m = divmod(m, 60)
    if h > 0: return f"{h}h {m}m {s}s"
    return f"{m}m {s}s"

def save_run_and_get_pbs(uid, mode, score, time_seconds, uname):
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute("INSERT INTO run_history VALUES (?, ?, ?, ?, ?, ?)", 
              (uid, mode, score, time_seconds, uname, datetime.datetime.now().isoformat()))
    
    # Best Time (Tie-breaker: Highest Score)
    c.execute("SELECT score, time_seconds FROM run_history WHERE user_id = ? AND mode = ? ORDER BY time_seconds ASC, score DESC LIMIT 1", (uid, mode))
    best_time_run = c.fetchone()
    
    # Best Score (Tie-breaker: Fastest Time)
    c.execute("SELECT score, time_seconds FROM run_history WHERE user_id = ? AND mode = ? ORDER BY score DESC, time_seconds ASC LIMIT 1", (uid, mode))
    best_score_run = c.fetchone()
    
    conn.commit(); conn.close()
    return best_time_run, best_score_run

def get_server_records(mode):
    """Fetches the global bests for a specific mode across all users."""
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    
    # Global Best Time (Tie-breaker: Highest Score)
    c.execute("SELECT score, time_seconds, user_display_name FROM run_history WHERE mode = ? ORDER BY time_seconds ASC, score DESC LIMIT 1", (mode,))
    global_best_time = c.fetchone()
    
    # Global Best Score (Tie-breaker: Fastest Time)
    c.execute("SELECT score, time_seconds, user_display_name FROM run_history WHERE mode = ? ORDER BY score DESC, time_seconds ASC LIMIT 1", (mode,))
    global_best_score = c.fetchone()
    
    conn.close()
    return global_best_time, global_best_score

def get_mode_leaderboards(mode):
    """Fetches the Top 5 scores and Top 5 fastest times for a specific mode."""
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    
    # Top 5 Scores (Tie-breaker: Faster Time)
    c.execute("""SELECT user_display_name, score, time_seconds FROM run_history 
                 WHERE mode = ? ORDER BY score DESC, time_seconds ASC LIMIT 5""", (mode,))
    top_scores = c.fetchall()
    
    # Top 5 Times (Tie-breaker: Higher Score)
    c.execute("""SELECT user_display_name, score, time_seconds FROM run_history 
                 WHERE mode = ? ORDER BY time_seconds ASC, score DESC LIMIT 5""", (mode,))
    top_times = c.fetchall()
    
    conn.close()
    return top_scores, top_times

def clear_session(uid):
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute("UPDATE stats SET current_mode = 'none', penalties = 0, grid = NULL WHERE user_id = ?", (uid,))
    c.execute("DELETE FROM solves WHERE user_id = ?", (uid,))
    conn.commit(); conn.close()
    if uid in user_active_terminals: user_active_terminals.pop(uid)

# --- 🎛️ UI INTERFACES ---
class ModeSelectView(discord.ui.View):
    def __init__(self, uid):
        super().__init__(timeout=None)
        self.uid = uid # Keep track of who asked for the menu

    async def start_game(self, interaction: discord.Interaction, selected_mode: str):
        # 1. Prevent other users from clicking someone else's menu buttons
        if interaction.user.id != self.uid:
            await interaction.response.send_message("❌ This uplink menu is not assigned to you.", ephemeral=True)
            return

        # 2. 🛑 THE OVERWRITE LOCK 🛑
        mode = get_user_mode(self.uid)
        if mode != "none":
            await interaction.response.send_message(f"❌ **ACTIVE UPLINK DETECTED.** You are currently running the `{mode.upper()}` protocol.\nYou must type `exit` in the chat to quit your current game before starting a new one.", ephemeral=True)
            return

        # 3. Generate the mission
        generate_user_mission(self.uid, selected_mode)
        user_grid = get_user_grid(self.uid)
        user_active_terminals[self.uid] = "1"
        q_data = ALL_QUESTIONS[user_grid["1"]]

        # 4. Acknowledge the button click and send the first question
        await interaction.response.send_message(
            f"📡 **UPLINK ESTABLISHED: {selected_mode.upper()} MODE.**\n"
            f"Routing you directly to your first target...\n\n"
            f"📟 **Q1** ({q_data['pts']} pts) -- ❌ UNSOLVED\n"
            f"**{q_data['q']}**"
        )

    # Define the 4 Buttons
    @discord.ui.button(label="Easy", style=discord.ButtonStyle.secondary, emoji="🟢")
    async def btn_easy(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.start_game(interaction, "easy")

    @discord.ui.button(label="Medium", style=discord.ButtonStyle.secondary, emoji="🟡")
    async def btn_mid(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.start_game(interaction, "medium")

    @discord.ui.button(label="Hard", style=discord.ButtonStyle.secondary, emoji="🔴")
    async def btn_hard(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.start_game(interaction, "hard")

    @discord.ui.button(label="Standard", style=discord.ButtonStyle.danger, emoji="💀")
    async def btn_std(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.start_game(interaction, "standard")


async def update_live_leaderboard():
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute("SELECT value FROM sys_config WHERE key = 'board_channel'")
    chan_row = c.fetchone()
    c.execute("SELECT value FROM sys_config WHERE key = 'board_message'")
    msg_row = c.fetchone()
    conn.close()

    if not chan_row or not msg_row:
        return # The board hasn't been spawned yet

    channel = bot.get_channel(chan_row[0])
    if not channel: return

    try:
        # Fetch the message we want to edit
        msg = await channel.fetch_message(msg_row[0])
        
        # Define our 4 modes, their titles, and their side-bar colors
        modes_config = [
            ("easy", "🟢 EASY MODE LEADERBOARD", 0x2ecc71),        # Green
            ("medium", "🟡 MEDIUM MODE LEADERBOARD", 0xf1c40f),    # Yellow
            ("hard", "🔴 HARD MODE LEADERBOARD", 0xe74c3c),        # Red
            ("standard", "💀 STANDARD MODE LEADERBOARD", 0x9b59b6) # Purple
        ]
        
        embeds_list = []
        
        for mode, title, color in modes_config:
            top_scores, top_times = get_mode_leaderboards(mode)
            
            embed = discord.Embed(title=title, color=color)
            
            # Format Scores Column
            score_text = ""
            for i, row in enumerate(top_scores, 1):
                score_text += f"**{i}.** {row[0]} — `{row[1]} pts` ({format_time(row[2])})\n"
            embed.add_field(name="🎯 TOP SCORES", value=score_text or "No records yet.", inline=True)

            # Format Times Column
            time_text = ""
            for i, row in enumerate(top_times, 1):
                time_text += f"**{i}.** {row[0]} — `{format_time(row[2])}` ({row[1]} pts)\n"
            embed.add_field(name="⏱️ FASTEST TIMES", value=time_text or "No records yet.", inline=True)
            
            # Only put the "Last Updated" timestamp on the very bottom embed
            if mode == "standard":
                embed.set_footer(text=f"Live Sync • Last Updated: {datetime.datetime.now().strftime('%H:%M:%S')}")
                
            embeds_list.append(embed)

        # Edit the existing message with all 4 embeds stacked together!
        global last_leaderboard_hash
        # Create a unique fingerprint of the current scores
        current_hash = hash(str(top_scores) + str(top_times))
        
        if current_hash == last_leaderboard_hash:
            return # The scores haven't changed! Skip the HTTP request.

        last_leaderboard_hash = current_hash
        await msg.edit(content="📡 **GLOBAL CTF NETWORK STATUS**", embeds=embeds_list)
        
    except discord.NotFound:
        pass # If the message was deleted, do nothing
    except Exception as e:
        print(f"Live Board Error: {e}")

@bot.command()
@commands.is_owner()
async def spawn_board(ctx):
    """Spawns the live updating leaderboard in the current channel."""
    # Send a temporary placeholder message
    msg = await ctx.send("📡 Initializing Live Board...")
    
    # Save the channel and message IDs to the database
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO sys_config (key, value) VALUES ('board_channel', ?)", (ctx.channel.id,))
    c.execute("INSERT OR REPLACE INTO sys_config (key, value) VALUES ('board_message', ?)", (msg.id,))
    conn.commit(); conn.close()
    
    # --- ⚡ THE FIX: WIPE THE CACHE SO IT IS FORCED TO UPDATE ---
    global last_leaderboard_hash
    last_leaderboard_hash = None 
    
    # Run an immediate update
    await update_live_leaderboard()

# --- 🎮 ADMIN COMMANDS ---
@bot.event
async def on_ready():
    print(f"✅ SYSTEM ONLINE: {bot.user.name} is ready for connections.")
    await bot.change_presence(activity=discord.Game(name="DM 'i' to play"))
    await update_live_leaderboard()

@bot.command()
@commands.is_owner()
async def reset_db(ctx):
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute("DROP TABLE IF EXISTS solves"); c.execute("DROP TABLE IF EXISTS stats") 
    c.execute("DROP TABLE IF EXISTS run_history")
    conn.commit(); conn.close(); init_db()
    user_active_terminals.clear()
    await ctx.send("🧹 **DATABASE WIPED CLEAN.** Systems reset.")

@bot.command()
@commands.is_owner()
async def force_boss(ctx):
    uid = ctx.author.id; uname = ctx.author.display_name
    mode = get_user_mode(uid)
    
    if mode != "standard":
        await ctx.send("❌ **ERROR:** You must be in `standard` mode to force the boss.")
        return
        
    user_grid = get_user_grid(uid)
    conn = sqlite3.connect(DB_NAME); c = conn.cursor()
    c.execute("SELECT terminal_id FROM solves WHERE user_id = ?", (uid,))
    already_solved = [str(row[0]) for row in c.fetchall()]
    
    dummy_solves = []; now = datetime.datetime.now().isoformat()

    for i in range(1, 31):
        term_str = str(i)
        if term_str not in already_solved:
            q_id = user_grid.get(term_str)
            pts = ALL_QUESTIONS[q_id]['pts'] if q_id else 0
            dummy_solves.append((uid, uname, term_str, pts, now))
            
    if dummy_solves:
        c.executemany("INSERT INTO solves (user_id, user_display_name, terminal_id, pts, timestamp) VALUES (?, ?, ?, ?, ?)", dummy_solves)
        conn.commit()
        
    conn.close()
    if uid in user_active_terminals: user_active_terminals.pop(uid)
        
    await ctx.send("🔓 **SYSTEM OVERRIDE ACCEPTED.** All 30 standard terminals bypassed. Type `0` to face the Deep Core.")

@bot.command(name="top")
async def show_top(ctx, mode: str = "standard"):
    """Displays the Top 5 leaderboards for a specific mode."""
    mode = mode.lower()
    if mode not in ["easy", "medium", "hard", "standard"]:
        await ctx.send("❌ **Invalid Mode.** Please choose: `easy`, `medium`, `hard`, or `standard`.")
        return

    # 1. Fetch the data using our helper
    top_scores, top_times = get_mode_leaderboards(mode)

    # 2. Build the Embed
    embed = discord.Embed(
        title=f"🏆 {mode.upper()} LEADERBOARDS",
        description=f"Current Top 5 Operators for **{mode.capitalize()}** Protocol.",
        color=0x00FF00 # Green for the command output
    )

    # 3. Format Top Scores Column
    score_text = ""
    for i, row in enumerate(top_scores, 1):
        # row[0] = name, row[1] = score
        score_text += f"**{i}.** {row[0]} — `{row[1]} pts` ({format_time(row[2])})\n"
    embed.add_field(name="🎯 TOP SCORES", value=score_text or "No records yet.", inline=True)

    # 4. Format Fastest Times Column
    time_text = ""
    for i, row in enumerate(top_times, 1):
        # row[0] = name, row[2] = time_seconds
        time_text += f"**{i}.** {row[0]} — `{format_time(row[2])}` ({row[1]} pts)\n"
    embed.add_field(name="⏱️ FASTEST TIMES", value=time_text or "No records yet.", inline=True)

    embed.set_footer(text=f"Requested by {ctx.author.display_name}")
    await ctx.send(embed=embed)

# --- 📩 DM HANDLER ---
@bot.event
async def on_message(message):
    if message.author == bot.user: return
    
    if not isinstance(message.channel, discord.DMChannel) and not message.content.startswith('*'):
        return

    if message.content.startswith('*'):
        await bot.process_commands(message)
        return
    
    if isinstance(message.channel, discord.DMChannel):
        uid = message.author.id
        uname = message.author.display_name  
        content = message.content.strip().lower()
        
        if uid not in verified_users:
            ensure_user_stats(uid, uname)
            verified_users.add(uid)
        
        mode = get_user_mode(uid)
        
        # =========================================================
        # 1. MENU & INITIALIZATION
        # =========================================================
        # Prevent any action if they haven't started a game, unless they are opening the menu
        if mode == "none" and content != "i":
            await message.channel.send("📡 **SYSTEM STANDBY.** Type `i` to open the uplink menu.")
            return

        if content == "i":
            if mode == "none":
                # Clean state: Send the base menu WITH the UI buttons
                await message.channel.send(MENU_CLEAN, view=ModeSelectView(uid))
            else:
                # Active state: Send the warning menu and inject their current mode
                await message.channel.send(MENU_ACTIVE.format(mode=mode.upper()))
            return

        # =========================================================
        # 2. EXIT COMMAND (Clean slate restart)
        # =========================================================
        if content == "exit":
            clear_session(uid)
            await message.channel.send("🔌 **UPLINK SEVERED.**\nYour session has been terminated and memory wiped.")
            await message.channel.send(MENU_CLEAN, view=ModeSelectView(uid))
            return
        # =========================================================
        # 2.5 THE GRID COMMAND ('q')
        # =========================================================
        if content == "q":
            user_grid = get_user_grid(uid)
            conn = sqlite3.connect(DB_NAME); c = conn.cursor()
            c.execute("SELECT terminal_id FROM solves WHERE user_id = ?", (uid,))
            user_solved = [str(row[0]) for row in c.fetchall()]
            conn.close()

            # --- ⚡ FAST STRING BUILDER ---
            grid_lines = [f"📊 **{mode.upper()} MISSION GRID**\n\n"]
            
            for term_num in range(1, len(user_grid) + 1):
                term_str = str(term_num)
                if term_str not in user_grid: continue
                q_pts = ALL_QUESTIONS[user_grid[term_str]]['pts']
                status = "✅" if term_str in user_solved else "❌"
                grid_lines.append(f"{status} **Q{term_str}** ({q_pts} pts)\n")

            if mode == "standard" and "0" in user_grid:
                boss_stat = "✅" if "0" in user_solved else ("🔒" if len(user_solved) < 30 else "🔓")
                grid_lines.append(f"\n{boss_stat} **Q0 (DEEP CORE)** (50 pts)\n")

            grid_text = "".join(grid_lines) # Assemble everything instantly
            
            for i in range(0, len(grid_text), 1950):
                await message.channel.send(grid_text[i:i+1950])
            return

        # =========================================================
        # 3. GAME STATE PREP
        # =========================================================
        user_grid = get_user_grid(uid)
        conn = sqlite3.connect(DB_NAME); c = conn.cursor()
        c.execute("SELECT terminal_id FROM solves WHERE user_id = ?", (uid,))
        user_solved = [str(row[0]) for row in c.fetchall()]
        conn.close()

        # =========================================================
        # 4. THE SWAP SYSTEM
        # =========================================================
        if content == "swap" or content == "change":
            term_id = None
            if uid in user_active_terminals: term_id = user_active_terminals[uid]
            else:
                await message.channel.send("❓ **NO ACTIVE TERMINAL.** Please view a terminal first (e.g., type `1`) before swapping.")
                return
            
            if term_id in user_grid:
                if term_id == "0" and len(user_solved) < 30:
                    await message.channel.send("🔒 **CLEARANCE DENIED.** You cannot reroute a terminal that is still locked.")
                    return
                if term_id in user_solved:
                    await message.channel.send("✅ **ALREADY BYPASSED.** You have already solved this terminal. No need to swap.")
                    return

                current_q_id = user_grid[term_id]
                q_data = ALL_QUESTIONS[current_q_id]
                tier = q_data["tier"]
                cost = 10 if term_id == "0" else 1 

                if get_total_score(uid) >= cost:
                    if tier == "easy": pool = EASY_KEYS
                    elif tier == "mid": pool = MID_KEYS
                    elif tier == "hard": pool = HARD_KEYS
                    else: pool = BOSS_KEYS

                    available_q = [q for q in pool if q not in user_grid.values()]
                    
                    if available_q:
                        new_q_id = random.choice(available_q)
                        swap_user_mission(uid, term_id, new_q_id)
                        
                        # 1. Apply the point deduction
                        add_penalty(uid, cost) 
                        
                        user_grid[term_id] = new_q_id
                        new_q_data = ALL_QUESTIONS[new_q_id]
                        old_ans_str = ", ".join(q_data["ans"])
                        
                        # 2. Fetch their brand new score after the deduction
                        remaining_pts = get_total_score(uid) 
                        
                        # 3. Add the remaining points to the message
                        await message.channel.send(
                            f"🔄 **TERMINAL REROUTED (-{cost}pt):**\n"
                            f"💳 **Points Remaining:** `{remaining_pts}`\n"
                            f"💡 **Previous Key:** `{old_ans_str}`\n\n"
                            f"📟 **Q{term_id}** is now a new mission.\n**{new_q_data['q']}**"
                        )
                    else: 
                        await message.channel.send("🚫 **ERROR.** No alternative terminals available in this security tier. You must solve it.")
                else: await message.channel.send(f"❌ **INSUFFICIENT CLEARANCE.** You need at least {cost} points to swap this terminal.")
            else: await message.channel.send("❓ **INVALID TERMINAL.** That terminal does not exist.")
            return

        # =========================================================
        # 5. TIER QUICK-FILTERS (easy, mid, hard)
        # =========================================================
        if content in ["easy", "mid", "medium", "hard"]:
            if mode != "standard":
                await message.channel.send(f"❌ **ERROR:** You are in `{mode.upper()}` mode. Filters only work in `STANDARD` mode.")
                return
            
            if content == "easy": t_range, icon = (1, 10), "🟢"
            elif content in ["mid", "medium"]: t_range, icon = (11, 20), "🟡"
            elif content == "hard": t_range, icon = (21, 30), "🔴"

            # --- ⚡ FAST STRING BUILDER ---
            filter_lines = [f"📑 **{content.upper()} TIER - UNSOLVED OBJECTIVES**\n------------------------------------------------\n"]
            unsolved_count = 0
            
            for i in range(t_range[0], t_range[1] + 1):
                term_str = str(i)
                if term_str in user_grid and term_str not in user_solved:
                    q_data = ALL_QUESTIONS[user_grid[term_str]]
                    filter_lines.append(f"{icon} **Q{term_str}**\n{q_data['q']}\n\n")
                    unsolved_count += 1

            if unsolved_count == 0:
                filter_lines.append(f"🎉 **ALL TARGETS CLEARED.** You have successfully solved every {content} question!")

            filter_text = "".join(filter_lines) # Assemble instantly
            
            for i in range(0, len(filter_text), 1950): 
                await message.channel.send(filter_text[i:i+1950])
            return
        
       # =========================================================
       # 6. SMART LOOKUP & SUBMISSION ROUTING
       # =========================================================
        is_lookup = content.isdigit() and content in user_grid
        term_id = None
        guess = None
        
        if uid in user_active_terminals:
            active_term = user_active_terminals[uid]
            temp_guess = message.content.strip()
            
            if is_lookup:
                q_data = ALL_QUESTIONS[user_grid[active_term]]
                if any(fuzz.ratio(temp_guess.lower(), a.lower()) >= 83 for a in q_data["ans"]):
                    term_id = active_term
                    guess = temp_guess.upper()
                    is_lookup = False 
            
            if not is_lookup:
                term_id = active_term
                guess = temp_guess.upper()

        if is_lookup:
            if content == "0" and len(user_solved) < 30:
                await message.channel.send("🔒 **ENCRYPTED.** Reach 30/30 solves to unlock the Deep Core.")
                return
            q_data = ALL_QUESTIONS[user_grid[content]]
            stat = "✅ SOLVED" if content in user_solved else "❌ UNSOLVED"
            await message.channel.send(f"📟 **Q{content}** ({q_data['pts']} pts) -- {stat}\n** {q_data['q']}**")
            user_active_terminals[uid] = content 
            return

        # =========================================================
        # 7. SUBMISSION LOGIC
        # =========================================================
        if term_id and guess:
            if term_id in user_grid and term_id not in user_solved:
                if term_id == "0" and len(user_solved) < 30:
                    await message.channel.send("🔒 **CLEARANCE DENIED.** The Deep Core remains locked.")
                    return

                q_data = ALL_QUESTIONS[user_grid[term_id]]
                
                is_correct = False
                
                # 1. Check for an exact match first (Ignores upper/lowercase)
                if guess.lower() in [a.lower() for a in q_data["ans"]]:
                    is_correct = True
                # 2. If it's not exact, try the fuzzy math for minor typos
                elif any(fuzz.ratio(guess, a.upper()) >= 83 for a in q_data["ans"]):
                    is_correct = True
                    
                if is_correct:
                    # --------------------------------------------
                    
                    add_solve(uid, uname, term_id, q_data["pts"])
                    user_solved.append(term_id)
                    
                    stored_ans = ", ".join(q_data["ans"])
                    await message.channel.send(f"✅ **CRACKED.**\n🔑 **Keys:** `{stored_ans}`\n📊 **Session Score:** `{get_total_score(uid)}`\n")

                    # --- WIN CONDITIONS ---
                    grid_size = 30 if mode == "standard" else 10

                    if mode == "standard" and len(user_solved) == 30:
                        boss_q = ALL_QUESTIONS[user_grid["0"]]
                        boss_text = (
                            "☣️ **DEEP CORE VULNERABILITY DETECTED.**\n"
                            "You have cleared all 30 standard terminals. The Final Logic Gate is now online.\n"
                            "------------------------------------------------\n"
                            f"{boss_q['q']}\n"
                            "------------------------------------------------"
                        )
                        await message.channel.send(boss_text)
                        user_active_terminals[uid] = "0"

                    # 👑 VICTORY ANNOUNCEMENT (All Modes)
                    elif (mode != "standard" and len(user_solved) == 10) or (mode == "standard" and term_id == "0"):
                        final_score = get_total_score(uid)
                        start_time = get_run_start(uid)
                        time_taken = (datetime.datetime.now() - start_time).total_seconds() if start_time else 0
                        
                        best_time_run, best_score_run = save_run_and_get_pbs(uid, mode, final_score, time_taken, uname)                        
                        top_5_scores, top_5_times = get_mode_leaderboards(mode)
                        
                        win_embed = discord.Embed(
                            title=f"👑 {mode.upper()} PROTOCOL COMPLETE", 
                            description=f"Excellent work, **{uname}**. Grid cleared.",
                            color=0xFFD700
                        )
                        
                        # Current Stats
                        win_embed.add_field(name="📊 THIS RUN", value=f"**Score:** `{final_score} pts`\n**Time:** `{format_time(time_taken)}`", inline=False)

                        # Top 5 Scores Column (Left)
                        score_text = ""
                        for i, row in enumerate(top_5_scores, 1):
                            score_text += f"**{i}.** {row[0]} — `{row[1]} pts` ({format_time(row[2])})\n"
                        win_embed.add_field(name="🏆 TOP 5 SCORES", value=score_text or "No records", inline=True)

                        # Top 5 Times Column (Right)
                        time_text = ""
                        for i, row in enumerate(top_5_times, 1):
                            time_text += f"**{i}.** {row[0]} — `{format_time(row[2])}` ({row[1]} pts)\n"
                        win_embed.add_field(name="⏱️ FASTEST 5", value=time_text or "No records", inline=True)

                        await message.channel.send(embed=win_embed)
                        user_active_terminals.pop(uid, None)
                        await update_live_leaderboard()

                        # --- 🔄 AUTO-EXIT & RESET ---
                        # Wipe their current game from the database
                        clear_session(uid)
                        
                        # Give them the main menu buttons so they can instantly play again!
                        await message.channel.send("🔌 **MISSION ACCOMPLISHED. UPLINK SEVERED.**\nYour session has been closed. Ready for new protocol.")
                        await message.channel.send("Type `i` to open the uplink menu.")

                    else:
                        next_term = None
                        current_num = int(term_id)
                        for i in range(current_num + 1, grid_size + 1):
                            if str(i) not in user_solved:
                                next_term = str(i); break
                        if not next_term:
                            for i in range(1, current_num):
                                if str(i) not in user_solved:
                                    next_term = str(i); break

                        if next_term:
                            nq = ALL_QUESTIONS[user_grid[next_term]]
                            icon = "🟢" if nq['pts'] == 1 else "🟡" if nq['pts'] == 2 else "🔴"
                            await message.channel.send(f"\n📡 **NEXT MISSION: Q{next_term}** ({icon} {nq['pts']} pts)\n**{nq['q']}**")
                            user_active_terminals[uid] = next_term
                
                else:
                    await message.channel.send("❌ **Access Denied.** Incorrect key, you can `swap` the terminal if you can't solve it.\n")
                    await message.channel.send(f"📟 **Q{term_id}** ({q_data['pts']} pts)\n**{q_data['q']}**")

bot.run(TOKEN)
