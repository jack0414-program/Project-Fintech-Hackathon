import React, { useEffect, useState } from 'react';
import { View, Text, ScrollView, TouchableOpacity, StyleSheet, TextInput, Modal, Alert } from 'react-native';
import { useApp } from '../context/AppContext';
import api from '../config/api';

export default function GoalsScreen() {
  const { state, dispatch, fetchAll } = useApp();
  const [modalVisible, setModalVisible] = useState(false);
  const [name, setName] = useState('');
  const [targetAmount, setTargetAmount] = useState('');
  const [emoji, setEmoji] = useState('🎯');

  useEffect(() => {
    fetchAll();
  }, []);

  const handleAddGoal = async () => {
    try {
      const { data } = await api.post('/goals', {
        name,
        target_amount: parseFloat(targetAmount),
        emoji
      });
      dispatch({ type: 'ADD_GOAL', payload: data.goal });
      setModalVisible(false);
      setName('');
      setTargetAmount('');
      setEmoji('🎯');
      Alert.alert('Success', `Goal created! +${data.xp_earned} XP`);
    } catch (error) {
      Alert.alert('Error', error.response?.data?.error || 'Failed to create goal');
    }
  };

  return (
    <View style={styles.container}>
      <ScrollView>
        <View style={styles.header}>
          <Text style={styles.title}>Your Goals</Text>
          <TouchableOpacity style={styles.addButton} onPress={() => setModalVisible(true)}>
            <Text style={styles.addButtonText}>+ New Goal</Text>
          </TouchableOpacity>
        </View>

        {state.goals.length === 0 ? (
          <View style={styles.emptyState}>
            <Text style={styles.emptyText}>No goals yet. Create your first goal!</Text>
          </View>
        ) : (
          state.goals.map((goal) => {
            const progress = (goal.saved_amount / goal.target_amount) * 100;
            return (
              <View key={goal.id} style={styles.goalCard}>
                <View style={styles.goalHeader}>
                  <Text style={styles.goalEmoji}>{goal.emoji}</Text>
                  <Text style={styles.goalName}>{goal.name}</Text>
                </View>
                <View style={styles.progressBar}>
                  <View style={[styles.progressFill, { width: `${Math.min(progress, 100)}%` }]} />
                </View>
                <View style={styles.goalFooter}>
                  <Text style={styles.goalAmount}>₹{goal.saved_amount} / ₹{goal.target_amount}</Text>
                  <Text style={styles.goalProgress}>{progress.toFixed(0)}%</Text>
                </View>
              </View>
            );
          })
        )}
      </ScrollView>

      <Modal visible={modalVisible} animationType="slide" transparent>
        <View style={styles.modalContainer}>
          <View style={styles.modalContent}>
            <Text style={styles.modalTitle}>Create New Goal</Text>
            
            <TextInput
              style={styles.input}
              placeholder="Goal Name"
              placeholderTextColor="#94A3B8"
              value={name}
              onChangeText={setName}
            />

            <TextInput
              style={styles.input}
              placeholder="Target Amount"
              placeholderTextColor="#94A3B8"
              value={targetAmount}
              onChangeText={setTargetAmount}
              keyboardType="numeric"
            />

            <TextInput
              style={styles.input}
              placeholder="Emoji (optional)"
              placeholderTextColor="#94A3B8"
              value={emoji}
              onChangeText={setEmoji}
            />

            <TouchableOpacity style={styles.submitButton} onPress={handleAddGoal}>
              <Text style={styles.submitButtonText}>Create Goal</Text>
            </TouchableOpacity>

            <TouchableOpacity onPress={() => setModalVisible(false)}>
              <Text style={styles.cancelText}>Cancel</Text>
            </TouchableOpacity>
          </View>
        </View>
      </Modal>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#0F0F1A' },
  header: { flexDirection: 'row', justifyContent: 'space-between', padding: 20, alignItems: 'center' },
  title: { fontSize: 24, fontWeight: 'bold', color: '#fff' },
  addButton: { backgroundColor: '#4F46E5', paddingHorizontal: 16, paddingVertical: 8, borderRadius: 8 },
  addButtonText: { color: '#fff', fontWeight: '600' },
  emptyState: { padding: 40, alignItems: 'center' },
  emptyText: { color: '#94A3B8', fontSize: 16, textAlign: 'center' },
  goalCard: { backgroundColor: '#1A1A2E', margin: 20, marginTop: 0, padding: 20, borderRadius: 16 },
  goalHeader: { flexDirection: 'row', alignItems: 'center', marginBottom: 16 },
  goalEmoji: { fontSize: 32, marginRight: 12 },
  goalName: { color: '#fff', fontSize: 18, fontWeight: '600', flex: 1 },
  progressBar: { height: 8, backgroundColor: '#2A2A3E', borderRadius: 4, marginBottom: 12 },
  progressFill: { height: '100%', backgroundColor: '#22C55E', borderRadius: 4 },
  goalFooter: { flexDirection: 'row', justifyContent: 'space-between' },
  goalAmount: { color: '#94A3B8', fontSize: 14 },
  goalProgress: { color: '#22C55E', fontSize: 14, fontWeight: '600' },
  modalContainer: { flex: 1, backgroundColor: 'rgba(0,0,0,0.8)', justifyContent: 'flex-end' },
  modalContent: { backgroundColor: '#1A1A2E', borderTopLeftRadius: 24, borderTopRightRadius: 24, padding: 24 },
  modalTitle: { color: '#fff', fontSize: 24, fontWeight: 'bold', marginBottom: 20 },
  input: { backgroundColor: '#2A2A3E', color: '#fff', padding: 16, borderRadius: 12, marginBottom: 16, fontSize: 16 },
  submitButton: { backgroundColor: '#4F46E5', padding: 16, borderRadius: 12, alignItems: 'center', marginBottom: 12 },
  submitButtonText: { color: '#fff', fontSize: 16, fontWeight: '600' },
  cancelText: { color: '#94A3B8', textAlign: 'center', fontSize: 14 },
});
