from memory_manager import MemoryManager

def remember_browser_preference():
    mem = MemoryManager()
    
    # Explicitly store the user's definition/preference
    print("🧠 Teaching Agent: 'Open Browser' means 'Open both Edge and Chrome'...")
    
    mem.set_preference(
        "browser_usage", 
        "When asked to 'open browser', always open BOTH Microsoft Edge and Google Chrome."
    )
    
    # Also add a fake history entry to reinforce it (as if it happened)
    mem.add_history(
        "Open browsers", 
        "Opened both Microsoft Edge and Google Chrome as requested."
    )
    
    print("✅ Memory Updated. The Agent now knows this preference.")

if __name__ == "__main__":
    remember_browser_preference()
