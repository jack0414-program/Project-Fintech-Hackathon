import React from 'react';
import { StyleSheet, View } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';
import * as Animatable from 'react-native-animatable';
import { colors, borderRadius, shadows } from '../theme';

const GradientCard = ({ 
  children, 
  gradient = colors.gradients.primary,
  style,
  animation = 'fadeInUp',
  delay = 0,
  ...props 
}) => {
  return (
    <Animatable.View
      animation={animation}
      delay={delay}
      duration={600}
      style={[styles.container, style]}
      {...props}
    >
      <LinearGradient
        colors={gradient}
        start={{ x: 0, y: 0 }}
        end={{ x: 1, y: 1 }}
        style={styles.gradient}
      >
        {children}
      </LinearGradient>
    </Animatable.View>
  );
};

const styles = StyleSheet.create({
  container: {
    borderRadius: borderRadius.xl,
    overflow: 'hidden',
    ...shadows.lg,
  },
  gradient: {
    padding: 20,
  },
});

export default GradientCard;
