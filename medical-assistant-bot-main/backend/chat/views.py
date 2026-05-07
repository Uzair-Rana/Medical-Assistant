import re
from collections import defaultdict
from django.db.models import Prefetch
from rest_framework.decorators import api_view
from rest_framework.response import Response
from diseases.models import DiseaseSymptoms, Symptoms

@api_view(['POST'])
def analyze_symptoms(request):
    """
    Expects JSON: { "symptoms_text": "I have fever and headache" }
    Returns: { "disease": "...", "confidence": ... }
    """
    text = request.data.get("symptoms_text", "").lower()
    if not text:
        return Response({"message": "No symptoms provided"}, status=400)

    clean_text = re.sub(r'[^a-zA-Z\s]', ' ', text)  # remove punctuation
    
    all_symptoms = Symptoms.objects.prefetch_related(
        Prefetch('diseasesymptoms_set', queryset=DiseaseSymptoms.objects.select_related('diseases'))
    ).all()

    scores = defaultdict(float)
    matched_symptoms = []

    for symptom in all_symptoms:
        symptom_name = symptom.name.lower()
        # For multi-word symptoms, check if phrase exists in text
        if symptom_name in clean_text:
            matched_symptoms.append(symptom)
            # Add weights from DiseaseSymptoms
            for mapping in symptom.diseasesymptoms_set.all():
                scores[mapping.diseases] += mapping.weight

    if not scores:
        return Response({'message': 'No Disease Matched', 'matched_symptoms': [s.name for s in matched_symptoms]})

    disease = max(scores, key=scores.get)

    return Response({
        'disease': disease.name,
        'confidence': round(scores[disease], 2),
        'matched_symptoms': [s.name for s in matched_symptoms]
    })