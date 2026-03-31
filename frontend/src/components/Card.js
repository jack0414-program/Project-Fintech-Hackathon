import React from 'react';
import { StyleSheet, View } from 'react-native';
import * as Animatable from 'react-native-animatable';
import { colors, borderRadius, shadows, spacing } from '../theme';

const Card = ({ 
  children, 
  style,
  animation = 'fadeInUp',
  delay = 0,
  elevated = true,
  ...props 
}) => {
  return (
    <Animatable.View
      animation={animation}
      delay={delay}
      duration={600}
      style={[
        styles.card,
        elevated && shadows.md,
        style
      ]}
      {...props}
    >
      {children}
    </Animatable.View>
  );
};

const styles = StyleSheet.create({
  card: {
    backgroundColor: colors.surface,
    borderRadius: borderRadius.lg,
    padding: spacing.base,
    borderWidth: 1,
    borderColor: colors.border,
  },
});

export default Card;
