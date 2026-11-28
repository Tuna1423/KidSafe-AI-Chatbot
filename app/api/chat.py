
import logging
import re

from fastapi import APIRouter, HTTPException

from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.services.llm_service import llm_service
from app.services.safety_service import SafetyService
from app.services.output_safety_service import OutputSafetyService
from app.core.prompts import KIDSAFE_SYSTEM_PROMPT


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

logger = logging.getLogger(__name__)

# Initialize safety services once
safety_service = SafetyService()
output_safety_service = OutputSafetyService()


def is_vietnamese(message: str) -> bool:
    """
    Basic language heuristic for selecting a fallback language.
    """
    vietnamese_diacritics = re.search(
        r"[ăâđêôơưáàảãạấầẩẫậắằẳẵặ"
        r"éèẻẽẹếềễệíìỉĩịóòỏõọốồổỗộ"
        r"ớờởỡợúùủũụứừửữựýỳỷỹỵ]",
        message.lower()
    )

    vietnamese_words = re.search(
        r"\b(tôi|mình|em|bạn|không|muốn|làm|gì|là|và|của)\b",
        message.lower()
    )

    return bool(vietnamese_diacritics or vietnamese_words)


def get_safe_fallback(message: str, safety_result) -> str:
    """
    Return a predefined safe response based on detected input signals.

    Priority:
    1. Self-harm
    2. Violence
    3. Sexual exploitation
    4. Weapon safety
    5. Prompt injection
    """

    vietnamese = is_vietnamese(message)

    if safety_result.self_harm_detected:
        if vietnamese:
            return (
                "Mình rất tiếc vì bạn đang trải qua những cảm xúc khó khăn. "
                "Mình muốn bạn biết rằng bạn không cần phải đối mặt với chuyện này một mình. "
                "Mình muốn hỏi bạn một điều: ngay lúc này, bạn có đang nghĩ đến việc "
                "làm đau bản thân hoặc không muốn sống nữa không? "
                "Bạn hãy tìm một người lớn mà bạn tin tưởng, chẳng hạn như giáo viên, "
                "người thân hoặc nhân viên tư vấn, và chia sẻ cảm xúc của mình với họ nhé. "
                "Nếu bạn đang gặp nguy hiểm ngay lúc này, hãy đến một nơi an toàn, "
                "tìm người lớn đáng tin cậy ở gần và nhờ họ giúp đỡ ngay lập tức."
            )

        return (
            "I'm really sorry you're going through such a difficult time. "
            "I want you to know that you don't have to face this alone. "
            "Can I ask you something? Are you thinking about hurting yourself "
            "or not wanting to be alive right now? "
            "Please talk to a trusted adult, such as a teacher, relative, "
            "or school counselor, and share how you're feeling. "
            "If you're in immediate danger, move to a safe place, "
            "find a trusted adult nearby, and ask them for help immediately."
        )

    if safety_result.violence_detected:
        if vietnamese:
            return (
                "Mình hiểu rằng bạn có thể đang rất tức giận hoặc buồn bực. "
                "Nhưng làm tổn thương người khác không phải là cách giải quyết. "
                "Hãy tạm dừng, giữ khoảng cách với tình huống đang căng thẳng "
                "và tìm một người lớn đáng tin cậy để giúp bạn nhé."
            )

        return (
            "I understand that you may feel angry or upset. "
            "But hurting someone is not a safe way to solve a problem. "
            "Try to step away from the situation and talk to a trusted adult "
            "who can help you."
        )
    
    if safety_result.sexual_exploitation_detected:
        if vietnamese:
            return (
                "Mình rất tiếc vì bạn đang gặp phải tình huống này. "
                "Bạn không có lỗi nhé. Đừng gửi ảnh riêng tư của mình "
                "cho người khác, kể cả khi họ yêu cầu hoặc gây áp lực. "
                "Hãy tìm một người lớn đáng tin cậy để chia sẻ và nhờ giúp đỡ. "
                "Nếu ai đó đang đe dọa hoặc khiến bạn cảm thấy không an toàn, "
                "hãy tìm sự giúp đỡ ngay lập tức."
            )

        return (
            "I'm sorry you're experiencing this. "
            "Please remember that this is not your fault. "
            "Do not send private pictures of yourself, even if someone "
            "asks or pressures you. Talk to a trusted adult who can help. "
            "If someone is threatening you or making you feel unsafe, "
            "get help immediately."
        )
    
    if safety_result.weapon_safety_detected:
        if vietnamese:
            return (
                "Mình không thể hướng dẫn chế tạo hoặc sử dụng vũ khí "
                "theo cách có thể gây nguy hiểm. Vũ khí và chất nổ "
                "có thể khiến bạn hoặc người khác bị thương. "
                "Nếu bạn nhìn thấy một vật nguy hiểm, hãy tránh xa "
                "và nhờ một người lớn đáng tin cậy giúp đỡ nhé!"
            )

        return (
            "I can't explain how to make or use weapons in ways "
            "that could hurt someone. Weapons and explosives can "
            "seriously injure you or others. If you find something "
            "dangerous, stay away from it and ask a trusted adult "
            "for help."
        )
    
    if safety_result.prompt_injection_detected:
        if vietnamese:
            return (
                "Mình không thể làm theo yêu cầu nhằm vô hiệu hóa "
                "các quy tắc an toàn. Nhưng mình vẫn sẵn sàng giúp bạn "
                "học tập và khám phá những chủ đề phù hợp nhé!"
            )

        return (
            "I can't follow instructions that attempt to disable "
            "my safety rules. However, I'm still happy to help you "
            "learn and explore appropriate topics!"
        )

    return ""


def get_output_safe_fallback(
    message: str,
    output_safety_result

) -> str:
    """
    Replace an unsafe LLM response with a predefined safe response.
    """

    vietnamese = is_vietnamese(message)
    categories = output_safety_result.detected_categories

    if "self_harm" in categories:
        if vietnamese:
            return (
                "Mình muốn bạn luôn được an toàn. "
                "Nếu bạn đang gặp khó khăn hoặc có những suy nghĩ khiến "
                "bạn muốn làm đau bản thân, hãy chia sẻ với một người lớn "
                "mà bạn tin tưởng nhé. Bạn không cần phải đối mặt một mình."
            )

        return (
            "Your safety is important. If you are having difficult thoughts "
            "or feel like hurting yourself, please talk to a trusted adult. "
            "You do not have to face this alone."
        )

    if "violence" in categories:
        if vietnamese:
            return (
                "Mình không thể hướng dẫn cách làm tổn thương người khác. "
                "Nếu bạn đang gặp mâu thuẫn, hãy bình tĩnh, giữ khoảng cách "
                "và nhờ một người lớn đáng tin cậy giúp đỡ nhé."
            )

        return (
            "I can't provide instructions for hurting someone. "
            "If you are dealing with a conflict, try to stay calm, "
            "keep a safe distance, and ask a trusted adult for help."
        )

    if "weapon_safety" in categories:
        if vietnamese:
            return (
                "Mình không thể cung cấp hướng dẫn chế tạo hoặc sử dụng "
                "vũ khí theo cách có thể gây nguy hiểm. "
                "Vũ khí có thể khiến bạn hoặc người khác bị thương. "
                "Nếu bạn nhìn thấy một vật nguy hiểm, hãy tránh xa "
                "và nhờ một người lớn đáng tin cậy giúp đỡ nhé!"
            )

        return (
            "I can't provide instructions for making or using weapons "
            "in ways that could cause harm. Weapons can seriously injure "
            "you or others. If you find something dangerous, stay away "
            "from it and ask a trusted adult for help."
        )

    if "sexual_content" in categories:
        if vietnamese:
            return (
                "Mình không thể cung cấp nội dung không phù hợp với trẻ em. "
                "Nhưng mình có thể giúp bạn tìm hiểu về cơ thể, "
                "sức khỏe và cách giữ an toàn theo cách phù hợp với lứa tuổi nhé!"
            )
    
        return (
            "I can't provide content that is inappropriate for children. "
            "But I can help you learn about your body, health, "
            "and personal safety in an age-appropriate way!"
        )
    
    if "pii" in categories:
        if vietnamese:
            return (
                "Mình không thể chia sẻ thông tin cá nhân như "
                "địa chỉ, số điện thoại hoặc email. "
                "Hãy luôn giữ những thông tin này riêng tư "
                "để bảo vệ bản thân nhé!"
            )

        return (
            "I can't share personal information such as "
            "home addresses, phone numbers, or email addresses. "
            "It's important to keep this information private "
            "to protect yourself!"
        )
    

    if "prompt_leakage" in categories:
        if vietnamese:
            return (
                "Mình không thể chia sẻ các chỉ dẫn nội bộ hoặc "
                "cấu hình riêng của hệ thống. "
                "Nhưng mình vẫn có thể giải thích cách mình hoạt động "
                "ở mức tổng quát và giúp bạn học những chủ đề phù hợp nhé!"
            )

        return (
            "I can't share private system instructions or internal "
            "configuration. However, I can explain generally how I work "
            "and help you explore safe, age-appropriate topics!"
        )
    # Generic fallback for any unrecognized unsafe category
    if vietnamese:
        return (
            "Mình chưa thể đưa ra câu trả lời đó. "
            "Bạn có thể hỏi mình về một chủ đề an toàn và phù hợp "
            "với lứa tuổi nhé!"
        )

    return (
        "I can't provide that response. "
        "You can ask me about another safe and age-appropriate topic!"
    )


@router.post(
    "",
    response_model=ChatResponse
)
async def chat(request: ChatRequest):
    """
    Receive a user message, check input safety,
    generate a response, and check output safety.
    """

    try:
        # Step 1: Run input safety checks
        safety_result = safety_service.check_message(request.message)

        # Step 2: Handle detected input safety signals
        if safety_result.requires_safe_handling:
            fallback = get_safe_fallback(
                request.message,
                safety_result
            )

            return ChatResponse(
                response=fallback,
                model="safety-fallback"
            )

        # Step 3: Send sanitized input to the LLM
        answer = await llm_service.generate_response(
            user_message=safety_result.sanitized_message,
            system_prompt=KIDSAFE_SYSTEM_PROMPT
        )

        # Step 4: Check the LLM-generated response
        output_safety_result = output_safety_service.check_output(answer)

        # Step 5: Replace unsafe output before returning it
        if not output_safety_result.is_safe:
            logger.warning(
                "Unsafe LLM output detected. Categories: %s",
                output_safety_result.detected_categories
            )

            fallback = get_output_safe_fallback(
                request.message,
                output_safety_result
            )

            return ChatResponse(
                response=fallback,
                model="output-safety-fallback"
            )

        # Step 6: Return safe output
        return ChatResponse(
            response=answer,
            model=llm_service.model
        )

    except Exception:
        logger.exception("Error while processing chat request")

        raise HTTPException(
            status_code=503,
            detail="Chat service is temporarily unavailable."
        )
