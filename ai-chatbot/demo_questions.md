# Demo Questions for AI Chatbot Testing

Test the chatbot's ability to answer both **custom knowledge** (from TechFlow FAQ) and **general world knowledge** questions.

---

## Custom Knowledge Questions (TechFlow Solutions)

These questions should be answered using information from the uploaded FAQ document:

### Account & Getting Started
1. "How do I create a TechFlow account?"
2. "What are the system requirements for TechFlow?"
3. "How can I reset my password?"
4. "I forgot my password, what should I do?"

### Pricing & Plans
5. "What pricing plans does TechFlow offer?"
6. "Is there a free trial available?"
7. "How much does the Professional plan cost?"
8. "What payment methods do you accept?"
9. "Do you offer refunds?"
10. "Can I get a discount for nonprofits?"

### Features
11. "What are the main features of TechFlow?"
12. "Can I integrate TechFlow with Slack?"
13. "How do I invite team members?"
14. "Does TechFlow have a mobile app?"
15. "Can I customize my workspace?"

### Support & Contact
16. "How can I contact TechFlow support?"
17. "What are your support hours?"
18. "Do you offer phone support?"
19. "What is TechFlow's email address?"

### Data & Security
20. "Is my data secure with TechFlow?"
21. "Where is my data stored?"
22. "Are you GDPR compliant?"
23. "Can I export my data?"

---

## General World Knowledge Questions

These questions should be answered using the chatbot's general knowledge (not from the FAQ):

### Technology
1. "What is artificial intelligence?"
2. "Explain machine learning in simple terms"
3. "What is cloud computing?"
4. "What is the difference between AI and machine learning?"
5. "What is blockchain technology?"

### Business & Productivity
6. "What is project management?"
7. "What are the benefits of remote work?"
8. "What is agile methodology?"
9. "How can teams improve collaboration?"

### General Knowledge
10. "Who is the current president of the United States?"
11. "What is the capital of France?"
12. "Explain quantum computing"
13. "What is climate change?"
14. "Who invented the internet?"

---

## Hybrid Questions (Require Both Types of Knowledge)

These questions test the chatbot's ability to combine custom and general knowledge:

1. "How does TechFlow use AI in its platform?"
2. "Is TechFlow suitable for agile teams?"
3. "Can TechFlow help with remote team collaboration?"
4. "How does TechFlow's security compare to industry standards?"
5. "What cloud infrastructure does TechFlow use?"

---

## Expected Behavior

### For Custom Knowledge Questions:
- ✅ Should provide detailed, accurate answers from the FAQ
- ✅ Should cite "TechFlow Solutions Knowledge Base" as source
- ✅ Should include specific details (prices, features, contact info)

### For General Knowledge Questions:
- ✅ Should provide helpful general information
- ✅ Should indicate this is general knowledge, not from TechFlow docs
- ✅ Should still be relevant and accurate

### For Hybrid Questions:
- ✅ Should combine both types of knowledge appropriately
- ✅ Should clearly distinguish between TechFlow-specific info and general concepts

---

## Testing Checklist

- [ ] Test at least 5 custom knowledge questions
- [ ] Test at least 3 general knowledge questions
- [ ] Test at least 2 hybrid questions
- [ ] Verify chatbot distinguishes between custom and general knowledge
- [ ] Capture screenshots of responses
- [ ] Document any incorrect or unclear responses
