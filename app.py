# Write Streamlit code to develop UI
import streamlit as st
import time
import os
from crewai import Agent, Task, Crew

# Set up environment variables (you can also use .env file)
# For security, set your API key as an environment variable or use st.secrets
if "OPENAI_API_KEY" not in os.environ:
    # You can use Streamlit secrets for better security
    api_key = st.text_input("Enter your OpenAI API Key:", type="password", key="api_key")
    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key
    else:
        st.warning("⚠️ Please enter your OpenAI API key to use CrewAI agents")
        st.stop()

# Function to simulate typing effect
def typing_effect(text, placeholder):
    """Display text with typing effect"""
    if len(text) > 500:  # For very long responses, reduce typing speed
        speed = 0.01
    else:
        speed = 0.05
    
    displayed_text = ""
    for char in text:
        displayed_text += char
        placeholder.markdown(displayed_text + "▋")  # Add cursor effect
        time.sleep(speed)
    placeholder.markdown(displayed_text)  # Final text without cursor

st.set_page_config(page_title='Vehicle Comparator Agent')
st.title('AI-Powered Vehicle Comparator with CrewAI')
st.subheader('Ask questions about vehicles, programming, or AI')

# CrewAI Agents Setup
@st.cache_resource
def setup_crew():
    # Vehicle Expert Agent
    vehicle_expert = Agent(
        role='Vehicle Comparison Expert',
        goal='Provide comprehensive vehicle comparisons and automotive advice',
        backstory="""You are an experienced automotive expert with deep knowledge of 
        cars, motorcycles, and all types of vehicles. You provide detailed comparisons, 
        specifications, and recommendations based on user needs.""",
        verbose=True,
        allow_delegation=False
    )
    
    # Programming Expert Agent
    programming_expert = Agent(
        role='Programming Expert',
        goal='Help users understand programming concepts and provide coding guidance',
        backstory="""You are a seasoned software developer with expertise in multiple 
        programming languages including Python, JavaScript, and more. You explain 
        complex concepts in simple terms.""",
        verbose=True,
        allow_delegation=False
    )
    
    # AI Expert Agent
    ai_expert = Agent(
        role='AI and Technology Expert',
        goal='Explain AI concepts and emerging technologies',
        backstory="""You are an AI researcher and technology expert who stays updated 
        with the latest developments in artificial intelligence, machine learning, 
        and emerging technologies.""",
        verbose=True,
        allow_delegation=False
    )
    
    return vehicle_expert, programming_expert, ai_expert

# Initialize CrewAI agents
try:
    vehicle_expert, programming_expert, ai_expert = setup_crew()
    crew_available = True
    st.success("🤖 CrewAI agents are ready!")
except Exception as e:
    crew_available = False
    st.warning(f"⚠️ CrewAI not available: {str(e)}. Using fallback responses.")

# Sidebar with agent info
with st.sidebar:
    st.header("🤖 AI Agents")
    if crew_available:
        st.success("✅ Vehicle Expert Agent")
        st.success("✅ Programming Expert Agent") 
        st.success("✅ AI Technology Expert Agent")
        
        st.markdown("---")
        st.subheader("💡 Try asking:")
        st.info("""
        **🚗 Vehicle Questions:**
        - Tesla vs BMW comparison
        - Best fuel-efficient cars
        - Electric vs hybrid cars
        
        **💻 Programming:**
        - How to learn Python?
        - What is machine learning?
        - Explain variables in coding
        
        **🤖 AI & Tech:**
        - What is agentic AI?
        - Future of artificial intelligence
        - Machine learning basics
        """)
    else:
        st.error("❌ CrewAI agents offline")
        st.info("Using basic Q&A responses")
        
        st.markdown("---")
        st.subheader("🔧 Troubleshooting")
        st.warning("Make sure to enter a valid OpenAI API key to enable AI agents.")

# dictionary in python
question_bank = {
    'what is the difference between sedan and suv': 'A sedan is a 4-door car with a separate trunk, while an SUV is a larger vehicle with higher ground clearance and more cargo space.',
    'which is better honda or toyota': 'Both Honda and Toyota are reliable brands. Toyota generally has better resale value, while Honda offers sportier driving experience.',
    'what is fuel efficiency': 'Fuel efficiency measures how far a vehicle can travel per unit of fuel, usually expressed as miles per gallon (MPG) or kilometers per liter.',
    'electric vs gasoline cars': 'Electric cars have zero emissions and lower operating costs, while gasoline cars have longer range and faster refueling.',
    'what is agentic ai': 'Agentic AI refers to AI systems that can act autonomously to achieve goals, make decisions, and take actions without constant human supervision.',
    'what is python': 'Python is a high-level, interpreted programming language known for its simplicity and readability. It\'s widely used for web development, data science, AI, and automation.',
    'python': 'Python is a popular programming language created by Guido van Rossum. It\'s great for beginners and used in many fields like web development, data analysis, and artificial intelligence.',
    'what is programming': 'Programming is the process of creating instructions for computers to solve problems or perform tasks using programming languages like Python, Java, or JavaScript.',
    'tesla vs bmw': 'Tesla focuses on electric vehicles with advanced autopilot features, while BMW offers luxury traditional and electric vehicles with superior build quality and driving dynamics.',
    'hybrid cars': 'Hybrid cars combine a gasoline engine with an electric motor to improve fuel efficiency and reduce emissions compared to traditional gasoline-only vehicles.'
}

# Function to find best match for user input
def find_best_answer(user_question):
    user_question = user_question.lower().strip()
    
    # Direct match
    if user_question in question_bank:
        return question_bank[user_question]
    
    # Check for partial matches and keywords
    keywords_map = {
        'python': ['python', 'programming language'],
        'sedan': ['sedan', 'suv', 'difference'],
        'honda': ['honda', 'toyota', 'better'],
        'toyota': ['honda', 'toyota', 'better'],
        'fuel': ['fuel', 'efficiency', 'mpg'],
        'electric': ['electric', 'gasoline', 'vs'],
        'agentic': ['agentic', 'ai'],
        'programming': ['programming', 'code', 'coding'],
        'tesla': ['tesla', 'bmw'],
        'bmw': ['tesla', 'bmw'],
        'hybrid': ['hybrid', 'cars']
    }
    
    for keyword, related_words in keywords_map.items():
        if any(word in user_question for word in related_words):
            # Find the question that contains this keyword
            for question, answer in question_bank.items():
                if keyword in question:
                    return answer
    
    return None

# CrewAI Response Function
def get_crewai_response(question, topic_type="general"):
    """Get response from appropriate CrewAI agent based on topic"""
    if not crew_available:
        return None
    
    try:
        # Determine which agent to use
        question_lower = question.lower()
        if any(keyword in question_lower for keyword in ['car', 'vehicle', 'sedan', 'suv', 'honda', 'toyota', 'tesla', 'bmw', 'fuel', 'electric', 'hybrid']):
            agent = vehicle_expert
            task_description = f"Answer this vehicle-related question comprehensively: {question}"
        elif any(keyword in question_lower for keyword in ['python', 'programming', 'code', 'coding', 'software', 'javascript', 'html', 'css', 'java']):
            agent = programming_expert
            task_description = f"Answer this programming question with clear explanations and examples: {question}"
        elif any(keyword in question_lower for keyword in ['ai', 'artificial intelligence', 'machine learning', 'agentic', 'technology', 'neural', 'deep learning']):
            agent = ai_expert
            task_description = f"Answer this AI/technology question with detailed insights: {question}"
        else:
            agent = ai_expert  # Default to AI expert for general questions
            task_description = f"Answer this general question helpfully and informatively: {question}"
        
        # Create task with better output expectations
        task = Task(
            description=task_description,
            agent=agent,
            expected_output="A comprehensive, helpful, and well-structured answer that directly addresses the user's question with relevant details and examples where appropriate."
        )
        
        # Create crew and execute
        crew = Crew(
            agents=[agent],
            tasks=[task],
            verbose=False  # Set to False to reduce console output
        )
        
        result = crew.kickoff()
        return str(result).strip()
        
    except Exception as e:
        st.error(f"CrewAI Error: {str(e)}")
        return None

# Create an empty Message List in Steamlit Session State
if 'messages' not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message['role']):
        st.markdown(message['content'])

user_input = st.chat_input('Type Your Question Here. Enter is Send')

if user_input:

    # The Question, asked by user
    message = {
        'role': 'user',
        'content': user_input
    }

    # Add the Question asked by user in Session State Message List
    st.session_state.messages.append(message)

    with st.chat_message(message['role']):
        st.markdown(message['content'])


    # Try CrewAI first, then fallback to local responses
    answer = None
    
    if crew_available:
        with st.spinner("🤖 AI agents are thinking..."):
            answer = get_crewai_response(user_input)
    
    # If CrewAI fails or not available, use local responses
    if not answer:
        answer = find_best_answer(user_input)
    
    if answer:
        # The Answer found using CrewAI or smart matching
        message = {
            'role': 'assistant',
            'content': answer
        }

        with st.chat_message(message['role']):
            placeholder = st.empty()
            typing_effect(answer, placeholder)
        
        st.session_state.messages.append(message)
            
    else:
        # If no answer found
        error_message = 'Sorry! I can help you with questions about vehicles, programming (Python), or AI. Try asking about car comparisons, Python programming, or agentic AI!'
        message = {
            'role': 'assistant',
            'content': error_message
        }

        with st.chat_message(message['role']):
            placeholder = st.empty()
            typing_effect(error_message, placeholder)
        
        st.session_state.messages.append(message)