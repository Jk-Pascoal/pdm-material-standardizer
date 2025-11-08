import React from 'react';
import { Box, Typography, Card, CardContent } from '@mui/material';

function HistoryPage() {
  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Histórico de Padronizações
      </Typography>
      
      <Card>
        <CardContent>
          <Typography variant="body1">
            Histórico de padronizações em desenvolvimento...
          </Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mt: 2 }}>
            Esta página mostrará o histórico de todas as padronizações
            realizadas no sistema.
          </Typography>
        </CardContent>
      </Card>
    </Box>
  );
}

export default HistoryPage;
