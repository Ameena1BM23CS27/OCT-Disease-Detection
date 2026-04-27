CUSTOM_CSS = """
<style>

.stApp {
    background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 100%);
}

.main-header {
    font-size: 3rem;
    font-weight: 700;
    background: linear-gradient(90deg, #ffd93d, #00d4ff, #6bcf7f, #ffd93d);
    background-size: 300% 100%;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: gradient-shift 4s ease infinite;
    text-align: center;
    margin-bottom: 0.5rem;
}

@keyframes gradient-shift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.sub-header {
    font-size: 1.2rem;
    color: #a0aec0;
    text-align: center;
    margin-bottom: 2rem;
}

.info-box {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    padding: 1.5rem;
    border-radius: 15px;
    border: 1px solid rgba(255,255,255,0.1);
    color: #cbd5e0;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a1f3a 0%, #0a0e27 100%);
}

</style>
"""

