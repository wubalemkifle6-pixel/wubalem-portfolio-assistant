
import os
import html
import logging

from dotenv import load_dotenv

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

from telegram.constants import ParseMode

from telegram.error import (
    BadRequest,
    TelegramError,
)

from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)


# =====================================================
# 1. CONFIGURATION
# =====================================================

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

BOT_NAME = "Wubalem Portfolio Assistant"

EMAIL = "wubalemkifle6@gmail.com"

LINKEDIN = (
    "https://www.linkedin.com/in/"
    "wubalem-kifle-a19b5a3b8/"
)

GITHUB = "https://github.com/wubalemkifle6-pixel"

TELEGRAM = "https://t.me/wube521"

BOT_LINK = "https://t.me/WubalemPortfolioBot"

PORTFOLIO = "https://my-portfolio-ten-phi-33.vercel.app/"


# =====================================================
# 2. LOGGING
# =====================================================

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

logger = logging.getLogger(__name__)


# =====================================================
# 3. PROJECT INFORMATION
# =====================================================

PROJECTS = {

    "library": {
        "name": "Smart Library & Book Cafe System",

        "description": (
            "A web-based library and cafe management "
            "application designed to organize library "
            "operations, book records, member management, "
            "borrowing activities, and cafe services. "
            "The application includes role-based access "
            "for different users."
        ),

        "technology": (
            "Next.js, TypeScript, PostgreSQL, Drizzle ORM"
        ),

        "demo": (
            "https://smart-library-caf-system-t37b.vercel.app/"
        ),

        "github": (
            "https://github.com/wubalemkifle6-pixel/"
            "smart-library-caf-system"
        ),
    },

    "student": {
        "name": "Student Performance Prediction",

        "description": (
            "A machine learning application developed "
            "to analyze student information, predict "
            "academic performance, and identify students "
            "who may need additional academic support."
        ),

        "technology": (
            "Python, Pandas, Scikit-learn, Streamlit"
        ),

        "demo": (
            "https://studentperformanceprediction-"
            "niebuza8vo7zaggxknvdyx.streamlit.app/"
        ),

        "github": (
            "https://github.com/wubalemkifle6-pixel/"
            "Student_Performance_Prediction"
        ),
    },

    "agriculture": {
        "name": "Smart Agriculture Management System",

        "description": (
            "An agriculture management platform designed "
            "to manage farm information, soil records, "
            "crop recommendations, harvests, and sales. "
            "Its backend provides API-based functionality "
            "and relational database management."
        ),

        "technology": (
            "Python, FastAPI, SQLAlchemy, PostgreSQL"
        ),

        "demo": None,

        "github": None,
    },

    "finance": {
        "name": "AI Personal Finance Management",

        "description": (
            "A personal finance application that explores "
            "expense management and machine learning-based "
            "expense categorization to help users organize "
            "their financial activities."
        ),

        "technology": (
            "Python, Streamlit, SQLite, Machine Learning"
        ),

        "demo": None,

        "github": None,
    },

    "sydro": {
        "name": "Sydro Application",

        "description": (
            "A collaborative academic software project "
            "focused on distributed application development "
            "and communication between Java-based systems."
        ),

        "technology": (
            "Java, Java RMI"
        ),

        "demo": None,

        "github": (
            "https://github.com/wubalemkifle6-pixel/sydro"
        ),
    },

}


# =====================================================
# 4. MAIN MENU
# =====================================================

def main_menu():

    keyboard = [

        [
            InlineKeyboardButton(
                "👨‍💻 About Me",
                callback_data="about"
            )
        ],

        [
            InlineKeyboardButton(
                "🎓 Education",
                callback_data="education"
            ),

            InlineKeyboardButton(
                "💻 Technical Skills",
                callback_data="skills"
            )
        ],

        [
            InlineKeyboardButton(
                "🚀 Software Projects",
                callback_data="projects"
            )
        ],

        [
            InlineKeyboardButton(
                "🛠 Development Experience",
                callback_data="experience"
            )
        ],

        [
            InlineKeyboardButton(
                "🎯 Career Objectives",
                callback_data="career"
            )
        ],

        [
            InlineKeyboardButton(
                "🌍 Professional Interests",
                callback_data="interests"
            )
        ],

        [
            InlineKeyboardButton(
                "📩 Contact & Social Links",
                callback_data="contact"
            )
        ],

        [
            InlineKeyboardButton(
                "🌐 Visit My Portfolio",
                url=PORTFOLIO
            )
        ],

        [
            InlineKeyboardButton(
                "💻 GitHub Profile",
                url=GITHUB
            )
        ],

    ]

    return InlineKeyboardMarkup(keyboard)


# =====================================================
# 5. PROJECT MENU
# =====================================================

def project_menu():

    keyboard = [

        [
            InlineKeyboardButton(
                "📚 Smart Library & Book Cafe",
                callback_data="project_library"
            )
        ],

        [
            InlineKeyboardButton(
                "📊 Student Performance Prediction",
                callback_data="project_student"
            )
        ],

        [
            InlineKeyboardButton(
                "🌱 Smart Agriculture Management",
                callback_data="project_agriculture"
            )
        ],

        [
            InlineKeyboardButton(
                "💰 AI Personal Finance",
                callback_data="project_finance"
            )
        ],

        [
            InlineKeyboardButton(
                "💻 Sydro Application",
                callback_data="project_sydro"
            )
        ],

        [
            InlineKeyboardButton(
                "🌐 Complete Portfolio Website",
                url=PORTFOLIO
            )
        ],

        [
            InlineKeyboardButton(
                "⬅️ Main Menu",
                callback_data="home"
            )
        ],

    ]

    return InlineKeyboardMarkup(keyboard)


# =====================================================
# 6. CONTACT MENU
# =====================================================

def contact_menu():

    keyboard = [

        [
            InlineKeyboardButton(
                "📧 Email Address",
                callback_data="email"
            )
        ],

        [
            InlineKeyboardButton(
                "💼 LinkedIn Profile",
                url=LINKEDIN
            )
        ],

        [
            InlineKeyboardButton(
                "💻 GitHub Profile",
                url=GITHUB
            )
        ],

        [
            InlineKeyboardButton(
                "📱 Message on Telegram",
                url=TELEGRAM
            )
        ],

        [
            InlineKeyboardButton(
                "🌐 Personal Portfolio",
                url=PORTFOLIO
            )
        ],

        [
            InlineKeyboardButton(
                "⬅️ Main Menu",
                callback_data="home"
            )
        ],

    ]

    return InlineKeyboardMarkup(keyboard)


# =====================================================
# 7. PORTFOLIO SECTION CONTENT
# =====================================================

SECTIONS = {

    "about": (
        "<b>👨‍💻 About Me</b>\n\n"

        "<b>Wubalem Kifle</b> is a Software Engineering "
        "student at Wachemo University, Ethiopia, with "
        "a strong interest in software development, "
        "problem-solving, and emerging technologies.\n\n"

        "His technical interests include building "
        "practical software applications, designing "
        "database-driven systems, developing web "
        "applications, and exploring artificial "
        "intelligence and machine learning.\n\n"

        "Through academic and personal projects, "
        "he continues to develop his programming "
        "capabilities, software design knowledge, "
        "and practical problem-solving skills.\n\n"

        "<b>Professional Focus</b>\n"
        "• Software Engineering\n"
        "• Full-Stack Development\n"
        "• Backend Development\n"
        "• Database Systems\n"
        "• Artificial Intelligence\n\n"

        "His goal is to contribute to useful technology "
        "solutions that address real-world challenges."
    ),

    "education": (
        "<b>🎓 EDUCATION & ACADEMIC BACKGROUND</b>\n\n"

        "<b>Institution:</b> Wachemo University\n"
        "<b>Field of Study:</b> Software Engineering\n"
        "<b>Location:</b> Ethiopia\n\n"

        "Currently pursuing academic studies in Software "
        "Engineering, developing knowledge in programming, "
        "software design, computing systems, and "
        "application development.\n\n"

        "<b>Academic Areas</b>\n"

        "• Programming and Object-Oriented Design\n"
        "• Database Management Systems\n"
        "• Software Engineering Principles\n"
        "• Data Structures and Algorithms\n"
        "• Distributed Systems\n"
        "• Cloud Computing\n"
        "• Artificial Intelligence and Machine Learning\n"
        "• Web Application Development\n\n"

        "Academic knowledge is strengthened through "
        "practical assignments, individual projects, "
        "and collaborative development activities."
    ),

    "skills": (
        "<b>💻 TECHNICAL EXPERTISE</b>\n\n"

        "<b>Programming Languages</b>\n"
        "• Java\n"
        "• Python\n"
        "• JavaScript\n\n"

        "<b>Frontend Development</b>\n"
        "• HTML5\n"
        "• CSS3\n"
        "• React\n\n"

        "<b>Backend Development</b>\n"
        "• Node.js\n"
        "• Express.js\n"
        "• FastAPI\n\n"

        "<b>Database Technologies</b>\n"
        "• PostgreSQL\n"
        "• MySQL\n"
        "• MongoDB\n"
        "• SQLite\n\n"

        "<b>Data Science & Machine Learning</b>\n"
        "• Pandas\n"
        "• Scikit-learn\n"
        "• Streamlit\n\n"

        "<b>Development Tools</b>\n"
        "• Git\n"
        "• GitHub\n"
        "• Visual Studio Code\n\n"

        "These technologies are applied through "
        "academic exercises and software development projects."
    ),

    "experience": (
        "<b>🛠 DEVELOPMENT EXPERIENCE</b>\n\n"

        "Practical software development experience "
        "gained through academic assignments, individual "
        "projects, and collaborative development work.\n\n"

        "<b>Areas of Practical Work</b>\n"

        "• Developing web-based management applications\n"
        "• Designing relational database structures\n"
        "• Building REST APIs using FastAPI\n"
        "• Implementing Java RMI communication\n"
        "• Developing machine learning applications\n"
        "• Working with frontend and backend technologies\n"
        "• Managing source code using Git and GitHub\n\n"

        "These activities provide opportunities to apply "
        "software engineering concepts and improve "
        "technical problem-solving abilities."
    ),

    "career": (
        "<b>🎯 CAREER OBJECTIVES</b>\n\n"

        "Wubalem aims to build a professional career "
        "in software engineering by designing and "
        "developing reliable, maintainable, and "
        "user-focused software applications.\n\n"

        "<b>Short-Term Objectives</b>\n"

        "• Gain practical industry experience through "
        "software engineering internships.\n"

        "• Strengthen backend and full-stack "
        "development capabilities.\n"

        "• Improve database design and API development skills.\n"

        "• Participate in collaborative software projects.\n\n"

        "<b>Long-Term Vision</b>\n"

        "To become a skilled software engineer capable "
        "of designing effective technology solutions, "
        "contributing to innovative development teams, "
        "and addressing meaningful real-world problems.\n\n"

        "Continuous learning, technical improvement, "
        "and professional growth remain important "
        "parts of this journey."
    ),

    "interests": (
        "<b>🌍 PROFESSIONAL INTERESTS</b>\n\n"

        "Areas of technology and professional development "
        "that Wubalem is particularly interested in:\n\n"

        "• Full-Stack Software Development\n"
        "• Backend Engineering and REST APIs\n"
        "• Database Design and Management\n"
        "• Artificial Intelligence and Machine Learning\n"
        "• Cloud Computing\n"
        "• Distributed Systems\n"
        "• Software Architecture\n"
        "• Technology Innovation and Problem-Solving\n\n"

        "He is committed to continuous learning and "
        "developing practical solutions through technology."
    ),

    "contact": (
        "<b>📩 CONTACT &amp; PROFESSIONAL NETWORK</b>\n\n"

        "For professional inquiries, internship "
        "opportunities, technical discussions, "
        "and potential collaborations, feel free "
        "to connect through the following channels.\n\n"

        "<b>📧 Email</b>\n"
        "wubalemkifle6@gmail.com\n\n"

        "<b>💼 LinkedIn</b>\n"
        "Professional networking and career connections.\n\n"

        "<b>💻 GitHub</b>\n"
        "Explore software development repositories.\n\n"

        "<b>📱 Telegram</b>\n"
        "Send a direct personal message.\n\n"

        "<b>🌐 Personal Portfolio</b>\n"
        "Explore the complete online portfolio.\n\n"

        "I welcome opportunities to learn, collaborate, "
        "and contribute to meaningful software projects."
    ),

}


# =====================================================
# 8. START COMMAND
# =====================================================

async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    message = (
        "👋 <b>WELCOME TO WUBALEM PORTFOLIO ASSISTANT</b>\n\n"

        "Your interactive guide to my professional profile, "
        "academic background, technical expertise, and "
        "software development projects.\n\n"

        "Explore my work, discover the technologies I use, "
        "and learn about my software engineering journey.\n\n"

        "Select a section below to explore my portfolio.\n\n"

        "💡 Use /start anytime to return to the main menu."
    )

    await update.message.reply_text(
        message,
        parse_mode=ParseMode.HTML,
        reply_markup=main_menu()
    )


# =====================================================
# 9. SHOW ALL PROJECTS
# =====================================================

async def show_projects(query):

    message = (
        "<b>🚀 SOFTWARE DEVELOPMENT PROJECTS</b>\n\n"

        "Explore selected academic and personal software "
        "development projects.\n\n"

        "Each project highlights practical implementation, "
        "technical problem-solving, and software engineering "
        "skills.\n\n"

        "Select a project to explore its description, "
        "technologies, live demonstration, and source code."
    )

    await query.edit_message_text(
        message,
        parse_mode=ParseMode.HTML,
        reply_markup=project_menu()
    )


# =====================================================
# 10. SHOW INDIVIDUAL PROJECT
# =====================================================

async def show_project(query, project_id):

    project = PROJECTS[project_id]

    name = html.escape(project["name"])

    description = html.escape(
        project["description"]
    )

    technology = html.escape(
        project["technology"]
    )

    message = (
        f"🚀 <b>{name}</b>\n\n"

        f"{description}\n\n"

        "<b>🛠 TECHNOLOGIES USED</b>\n"
        f"{technology}\n\n"

        "<b>🔗 PROJECT RESOURCES</b>\n"
        "Use the buttons below to explore this project."
    )

    keyboard = []

    if project["demo"]:

        keyboard.append([
            InlineKeyboardButton(
                "🌐 View Live Demo",
                url=project["demo"]
            )
        ])

    if project["github"]:

        keyboard.append([
            InlineKeyboardButton(
                "💻 GitHub Repository",
                url=project["github"]
            )
        ])

    if not project["demo"] and not project["github"]:

        message += (
            "\n\n<i>Public demonstration and source "
            "code links are not available yet.</i>"
        )

    keyboard.extend([

        [
            InlineKeyboardButton(
                "⬅️ All Projects",
                callback_data="projects"
            )
        ],

        [
            InlineKeyboardButton(
                "🏠 Main Menu",
                callback_data="home"
            )
        ],

    ])

    await query.edit_message_text(
        message,
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# =====================================================
# 11. SHOW CONTACT INFORMATION
# =====================================================

async def contact_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    await update.message.reply_text(
        SECTIONS["contact"],
        parse_mode=ParseMode.HTML,
        reply_markup=contact_menu()
    )


# =====================================================
# 12. HELP COMMAND
# =====================================================

async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    message = (
        "<b>WUBALEM PORTFOLIO ASSISTANT - HELP</b>\n\n"

        "<b>Available Commands</b>\n\n"

        "/start - Open the main portfolio menu\n"
        "/projects - Explore software projects\n"
        "/contact - View contact information\n"
        "/help - Display this help message\n\n"

        "You can also use the interactive buttons "
        "to explore the portfolio."
    )

    await update.message.reply_text(
        message,
        parse_mode=ParseMode.HTML,
        reply_markup=main_menu()
    )


# =====================================================
# 13. PROJECT COMMAND
# =====================================================

async def projects_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    await update.message.reply_text(
        "<b>🚀 SOFTWARE DEVELOPMENT PROJECTS</b>\n\n"
        "Select the button below to explore my projects.",
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup([
            [
                InlineKeyboardButton(
                    "Explore Projects",
                    callback_data="projects"
                )
            ]
        ])
    )


# =====================================================
# 14. SAFE MESSAGE EDIT
# =====================================================

async def safe_edit(
    query,
    message,
    keyboard
):

    try:

        await query.edit_message_text(
            message,
            parse_mode=ParseMode.HTML,
            reply_markup=keyboard
        )

    except BadRequest as error:

        error_message = str(error).lower()

        if "message is not modified" in error_message:

            logger.info(
                "Telegram message already contains this content."
            )

            return

        logger.warning(
            "Could not edit Telegram message: %s",
            error
        )

        try:

            await query.message.reply_text(
                "Please send /start to open a fresh portfolio menu."
            )

        except TelegramError as reply_error:

            logger.error(
                "Could not send fallback message: %s",
                reply_error
            )


# =====================================================
# 15. BUTTON HANDLER
# =====================================================

async def menu_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    query = update.callback_query

    if query is None:
        return

    section = query.data

    try:

        await query.answer()

    except BadRequest as error:

        logger.warning(
            "Telegram callback response expired: %s",
            error
        )

    except TelegramError as error:

        logger.warning(
            "Could not answer callback query: %s",
            error
        )

    # MAIN MENU

    if section == "home":

        message = (
            "<b>👋 WELCOME TO WUBALEM PORTFOLIO ASSISTANT</b>\n\n"

            "Your interactive guide to my professional "
            "profile, academic background, technical "
            "expertise, and software projects.\n\n"

            "Select a section below to explore my portfolio."
        )

        await safe_edit(
            query,
            message,
            main_menu()
        )

        return

    # PROJECT MENU

    if section == "projects":

        await show_projects(query)

        return

    # INDIVIDUAL PROJECT

    if section.startswith("project_"):

        project_id = section.replace(
            "project_",
            "",
            1
        )

        if project_id in PROJECTS:

            await show_project(
                query,
                project_id
            )

        return

    # CONTACT SECTION

    if section == "contact":

        await safe_edit(
            query,
            SECTIONS["contact"],
            contact_menu()
        )

        return

    # EMAIL BUTTON

    if section == "email":

        await safe_edit(
            query,
            "<b>📧 Email Address</b>\n\n"
            "You can contact Wubalem at:\n"
            f"<code>{EMAIL}</code>",
            contact_menu()
        )

        return

    # OTHER PORTFOLIO SECTIONS

    if section in SECTIONS:

        keyboard = InlineKeyboardMarkup([

            [
                InlineKeyboardButton(
                    "⬅️ Main Menu",
                    callback_data="home"
                )
            ],

            [
                InlineKeyboardButton(
                    "🌐 Visit Portfolio Website",
                    url=PORTFOLIO
                )
            ],

        ])

        await safe_edit(
            query,
            SECTIONS[section],
            keyboard
        )

        return


# =====================================================
# 16. GLOBAL ERROR HANDLER
# =====================================================

async def error_handler(
    update: object,
    context: ContextTypes.DEFAULT_TYPE
):

    logger.error(
        "An error occurred while processing an update:",
        exc_info=context.error
    )


# =====================================================
# 17. MAIN APPLICATION - RENDER WEBHOOK
# =====================================================

def main():

    if not TOKEN:

        raise ValueError(
            "BOT_TOKEN is missing. Configure it in Render."
        )

    render_url = os.getenv("RENDER_EXTERNAL_URL")

    port = int(
        os.getenv("PORT", "10000")
    )

    webhook_secret = os.getenv("WEBHOOK_SECRET")

    if not render_url:

        raise ValueError(
            "RENDER_EXTERNAL_URL is missing."
        )

    if not webhook_secret:

        raise ValueError(
            "WEBHOOK_SECRET is missing."
        )

    # Create Telegram application

    app = (
        Application.builder()
        .token(TOKEN)
        .build()
    )

    # Register commands

    app.add_handler(
        CommandHandler("start", start)
    )

    app.add_handler(
        CommandHandler("help", help_command)
    )

    app.add_handler(
        CommandHandler("projects", projects_command)
    )

    app.add_handler(
        CommandHandler("contact", contact_command)
    )

    # Register interactive buttons

    app.add_handler(
        CallbackQueryHandler(menu_handler)
    )

    # Register global error handler

    app.add_error_handler(
        error_handler
    )

    print("=" * 50)
    print("WUBALEM PORTFOLIO ASSISTANT")
    print("Starting Telegram webhook...")
    print("Render URL:", render_url)
    print("Port:", port)
    print("=" * 50)

    # Start webhook server

    app.run_webhook(
        listen="0.0.0.0",
        port=port,
        url_path="telegram",
        webhook_url=f"{render_url}/telegram",
        secret_token=webhook_secret,
        drop_pending_updates=True,
        allowed_updates=Update.ALL_TYPES
    )


# =====================================================
# 18. RUN BOT
# =====================================================

if __name__ == "__main__":

    main()
