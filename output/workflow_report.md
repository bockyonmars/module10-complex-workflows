# Module 10 Workflow Report

## Workflow Diagram

```mermaid
flowchart TD
    A[Load text documents] --> B[Clean and normalize text]
    B --> C[Summarize each document]
    C --> D[Analyze sentiment and risk]
    D --> E[Extract action items]
    E --> F[Create JSON results]
    F --> G[Create Markdown workflow report]
```

## Document Analysis Results

### Product Launch

- File: `product_launch.txt`
- Word count: 71
- Sentence count: 6
- Sentiment: positive
- Themes: launch, update, feature, before, product, preparing

**Summary**

Product Launch Update The team is preparing to launch the patient appointment feature next month. Early testers said the booking process is easy to understand, but they also requested clearer cancellation instructions.

**Risks**

- A risk is that hospital staff may not be trained before the first release.

**Action Items**

- Product Launch Update The team is preparing to launch the patient appointment feature next month.
- The design team should update the help text before launch.
- The engineering team must complete final testing by Friday.

### Security Review

- File: `security_review.txt`
- Word count: 59
- Sentence count: 5
- Sentiment: neutral
- Themes: review, billing, security, notes, found, role

**Summary**

Security Review Notes The review found that role-based access is working for doctors, nurses, and reception staff. This is important because billing records contain sensitive patient and financial information.

**Risks**

- However, audit log coverage is incomplete for billing changes.
- This is important because billing records contain sensitive patient and financial information.

**Action Items**

- The team needs to add tracking for edited invoices, deleted payments, and manually adjusted discounts.
- A high priority action is to test authorization rules before production deployment.

### Support Feedback

- File: `support_feedback.txt`
- Word count: 67
- Sentence count: 6
- Sentiment: neutral
- Themes: results, support, lab, appear, after, customer

**Summary**

Customer Support Feedback Support tickets increased this week because some users could not find their lab results. The main concern is confusion around the difference between pending and completed lab results.

**Risks**

- The main concern is confusion around the difference between pending and completed lab results.

**Action Items**

- The product should explain that results only appear after review by a clinician.
- The documentation team should publish a short guide.
