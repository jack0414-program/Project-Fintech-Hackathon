import React from 'react';
import { View, Text, TouchableOpacity, StyleSheet } from 'react-native';

export default function OnboardingScreen({ navigation }) {
  return (
    <View style={styles.container}>
      <Text style={styles.emoji}>💰</Text>
      <Text style={styles.title}>Welcome to MoneyMate</Text>
      <Text style={styles.subtitle}>Your personal finance companion for smarter money management</Text>
      
      <View style={styles.features}>
        <Text style={styles.feature}>📊 Track expenses & income</Text>
        <Text style={styles.feature}>🎯 Set & achieve savings goals</Text>
        <Text style={styles.feature}>🤖 AI-powered financial advice</Text>
        <Text style={styles.feature}>🏆 Earn XP & badges</Text>
      </View>

      <TouchableOpacity style={styles.button} onPress={() => navigation.navigate('Register')}>
        <Text style={styles.buttonText}>Get Started</Text>
      </TouchableOpacity>
      
      <TouchableOpacity onPress={() => navigation.navigate('Login')}>
        <Text style={styles.link}>Already have an account? Login</Text>
      </TouchableOpacity>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#0F0F1A', padding: 20, justifyContent: 'center', alignItems: 'center' },
  emoji: { fontSize: 80, marginBottom: 24 },
  title: { fontSize: 32, fontWeight: 'bold', color: '#fff', marginBottom: 12, textAlign: 'center' },
  subtitle: { fontSize: 16, color: '#94A3B8', marginBottom: 40, textAlign: 'center', paddingHorizontal: 20 },
  features: { marginBottom: 40 },
  feature: { color: '#fff', fontSize: 18, marginBottom: 16, textAlign: 'center' },
  button: { backgroundColor: '#4F46E5', paddingHorizontal: 48, paddingVertical: 16, borderRadius: 12, marginBottom: 16 },
  buttonText: { color: '#fff', fontSize: 18, fontWeight: '600' },
  link: { color: '#4F46E5', fontSize: 14 },
});
