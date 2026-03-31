import React from 'react';
import { View, Text, ScrollView, StyleSheet, TouchableOpacity } from 'react-native';

const lessons = [
  { id: 1, title: 'Budgeting Basics', emoji: '💰', description: 'Learn how to create and stick to a budget' },
  { id: 2, title: 'Saving Strategies', emoji: '🏦', description: 'Smart ways to save money every month' },
  { id: 3, title: 'Investing 101', emoji: '📈', description: 'Introduction to stocks, mutual funds, and more' },
  { id: 4, title: 'Emergency Fund', emoji: '🆘', description: 'Why you need one and how to build it' },
  { id: 5, title: 'Credit Cards', emoji: '💳', description: 'Using credit cards responsibly' },
  { id: 6, title: 'Tax Planning', emoji: '📊', description: 'Basic tax-saving strategies for beginners' },
];

export default function LearnScreen() {
  return (
    <View style={styles.container}>
      <ScrollView>
        <View style={styles.header}>
          <Text style={styles.title}>Learn Finance</Text>
          <Text style={styles.subtitle}>Build your financial knowledge</Text>
        </View>

        {lessons.map((lesson) => (
          <TouchableOpacity key={lesson.id} style={styles.lessonCard}>
            <Text style={styles.lessonEmoji}>{lesson.emoji}</Text>
            <View style={styles.lessonContent}>
              <Text style={styles.lessonTitle}>{lesson.title}</Text>
              <Text style={styles.lessonDescription}>{lesson.description}</Text>
            </View>
          </TouchableOpacity>
        ))}
      </ScrollView>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#0F0F1A' },
  header: { padding: 20 },
  title: { fontSize: 28, fontWeight: 'bold', color: '#fff', marginBottom: 8 },
  subtitle: { fontSize: 16, color: '#94A3B8' },
  lessonCard: { backgroundColor: '#1A1A2E', marginHorizontal: 20, marginBottom: 16, padding: 20, borderRadius: 16, flexDirection: 'row', alignItems: 'center' },
  lessonEmoji: { fontSize: 40, marginRight: 16 },
  lessonContent: { flex: 1 },
  lessonTitle: { color: '#fff', fontSize: 18, fontWeight: '600', marginBottom: 4 },
  lessonDescription: { color: '#94A3B8', fontSize: 14 },
});
